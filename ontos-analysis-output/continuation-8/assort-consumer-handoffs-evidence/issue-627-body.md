Parent: #620

# Assortment Public Contracts and Consumers

**Aktuální sjednocená specifikace.** Všichni consumers používají stejný canonical Assortment decision/currentness model. Projection, stored evidence, approval, cache ani event nevytvářejí alternativní authority.

## Authoritative evaluation model

Authoritative `VISIBILITY`/`PURCHASE` používá podle exact decision materiality:

- Fact Currentness Evidence pro exact facts;
- `Owner-Verifiable Set Completeness Evidence` pro každý material set-valued input;
- final revalidation obou proof classes před `ELIGIBLE`/`INELIGIBLE`.

Typické material sets:

- applicable Closed Boundaries;
- Commerce Customer Group Memberships;
- ordinary Candidate-producing Binding/applicability state;
- Catalog classification/ancestry pokud mění matching.

Returned rows being Current never implies complete material set.

## Identified-subject Boundary path

For exact identified subject:

- prove complete applicable Boundary set for exact subject/Purpose/context;
- authoritative no-Boundary → ordinary resolution;
- one unique maximal immutable Boundary → evaluate target against complete Admission Set;
- complete maximal equal/incomparable set → Boundary configuration conflict → `INDETERMINATE`;
- non-admitted target → `INELIGIBLE`;
- admitted target → ordinary resolution.

Strictly narrower Boundary replaces broader admission meaning. Admission Sets are never unioned/intersected.

## Ordinary resolution path

After admission/no-Boundary, consumer-facing Current proof must be based on complete material ordinary Candidate-producing state. Observed ALLOW subset is not authoritative ELIGIBLE if unseen Candidate can change maximality/conflict.

Missing Configuration likewise requires complete relevant ordinary state.

## Storefront detail and direct access

Protected Product detail/direct access uses authoritative Current Product-level VISIBILITY with all material fact-currentness and set-completeness proofs. URL/route/Search/menu/sitemap do not create or bypass eligibility.

A previous Search/Listing hit creates no entitlement to protected detail. A Product safely listed earlier may later fail authoritative Current VISIBILITY after a source change.

Closed PURCHASE Boundary does not itself hide Product.

## Listing and Search disclosure safety

Listing/Search may use an `Assortment Search Projection`, but Product inclusion is a disclosure act governed by the Assortment-owned `Assortment Discovery Disclosure Contract` for the exact request context.

Canonical authority separation:

- projection hit is not canonical `ELIGIBLE`;
- omission is not canonical `INELIGIBLE`;
- projection/cache completeness is not `Owner-Verifiable Set Completeness Evidence`;
- protected detail/PURCHASE uses authoritative evaluation.

The Disclosure Contract is one-way and conservative:

```text
contract establishes safe inclusion for exact context
  -> Product may be listed

contract cannot establish safe inclusion
  -> omit Product
```

Search/Listing does not own or invent this business guarantee. Stale, uncertain, unverifiable or wrong-scope projection state therefore causes omission rather than optimistic exposure.

Omission does not create Assortment DENY, Missing Configuration or authoritative Decision Evidence. Temporary false-negative omission is permitted when safe disclosure cannot be established; uncertainty-driven false-positive disclosure is not.

Known invalidation ends reliance on an old positive projection entry until the Discovery Disclosure Contract is established again for replacement state. Event silence, TTL, cache age, projection timestamp, revision/hash, final index build or known event offset do not by themselves establish continued disclosure safety.

### Partial Assortment Discovery Result

If loss of disclosure coverage is localized, Listing/Search may internally retain the remaining covered Products as a `Partial Assortment Discovery Result`.

`Partial` has one exact business meaning: the discovery flow knows that at least one Product/slice inside the requested discovery scope was omitted because the Discovery Disclosure Contract could not establish safe inclusion.

Partial is an Assortment-owned internal discovery/result-set state. It is not an Assortment Decision Outcome and is not automatically public response metadata.

A Partial Assortment Discovery Result does not claim canonical visibility completeness. The inverse inference is also forbidden: absence of the Partial state never upgrades a Search/List projection to a complete canonical visible-Product set or to Owner-Verifiable Set Completeness Evidence.

If no Product in the requested discovery scope has safe inclusion coverage, an empty internal Partial Assortment Discovery Result is legitimate and still does not mean every Product is authoritative INELIGIBLE.

### Public representation of Partial state

Whether an external Storefront/Search response exposes Partial or generic incomplete/degraded metadata is governed by that public consumer surface's information-disclosure contract.

The public contract may expose such metadata only when the metadata itself is explicitly classified as safe for that audience. It may reduce what metadata is exposed, but it cannot broaden Product inclusion beyond the Assortment Discovery Disclosure Contract.

Unless the public consumer contract explicitly permits it, the external response returns only safely includable Products and does not expose:

- a Partial indicator;
- omitted Product count;
- omitted Product identities;
- Assortment policy reasons or paths for omission.

Canonical invariants:

```text
internal Partial state
  != automatic public Partial indicator

absence of public Partial/degradation indicator
  != canonical complete visible-Product set
```

### Assortment Discovery Disclosure Equivalence

Cross-subject/cross-scope reuse requires `Assortment Discovery Disclosure Equivalence` established by the Assortment-owned Disclosure Contract.

A broader shared/Guest projection cannot fill an uncertain narrower SUBJECT/GROUP/Boundary-sensitive slice unless that Equivalence is established for the exact Product/request context. Matching Tenant, Product, cache key or a broader SHARED result does not establish it locally. Higher recall never justifies broadening the audience.

Projection must not disclose protected Rule/Binding/Boundary/Membership reasons outside governed information scope.

## Exact PURCHASE evaluation

The unit of one independent PURCHASE evaluation is `Assortment Purchase Constituent`: exactly one exact Catalog Selection. Non-Set purchase has one constituent. Set purchase has the top-level Set constituent plus every required exact non-set component constituent from the pinned `Set Composition Revision`.

`Assortment Purchase Constituent` is distinct from `Assortment Candidate`: constituent identifies the Catalog Selection under evaluation; Candidate is one Binding+Revision pair participating in that constituent's ordinary resolver.

No silent substitution of Variant, Package Option, Product Configuration, Quantity, component, Market, Storefront or subject.

For a Set Product, Catalog supplies the complete constituent identity set from the pinned composition. Assortment independently evaluates constituents under the same subject/context and composes their typed outcomes:

```text
any constituent INELIGIBLE -> Set INELIGIBLE
no constituent INELIGIBLE + any constituent INDETERMINATE -> Set INDETERMINATE
all constituents ELIGIBLE -> Set ELIGIBLE
```

Every evaluated constituent keeps its own Boundary path, ordinary Candidate set and Currentness/completeness proof. Component Candidates are never inserted into the Set resolver. This is PURCHASE outcome composition, not a new selector, specificity axis or DENY-overrides rule.

An authoritative constituent INELIGIBLE may short-circuit the conjunction; no outcome is fabricated for unevaluated siblings. Positive Set ELIGIBLE requires authoritative ELIGIBLE for every required constituent.

A Set cannot bypass an Assortment restriction on a required component. Conversely, eligible components cannot override an ineligible Set. VISIBILITY remains Product-level and does not automatically traverse component visibility.

## Cart

Cart may store prospective/historical Decision Evidence but stored ELIGIBLE is not entitlement.

A material set can become stale even if all previously observed resources remain unchanged—for example by insertion of a new matching Boundary/Binding/Membership/classification. Cart must not infer continued Currentness from old rows/cache/events.

For Set lines, Cart evidence must pin the exact Set Composition Revision and complete Assortment Purchase Constituent identity set. It preserves the constituent Assortment outcomes/evidence actually established to explain the composed PURCHASE result; it must not retain only the top-level Set outcome, flatten Candidate sets, or fabricate outcomes for constituents not needed after an authoritative deny.

## Checkout

Checkout uses authoritative Current PURCHASE constituent decisions with complete material fact+set proof, or usable bounded Confirmation coverage according to #699. Cart-time success is insufficient.

For Set purchase, Checkout requires authoritative Assortment coverage for every required constituent needed for positive Set eligibility. A top-level Set ELIGIBLE result without current/guaranteed component coverage is insufficient.

## Purchase Proposal and Approval

Proposal/Approval preserves exact reviewed Decision Evidence, including material Set Completeness Evidence identities/meaning. Approval is not future entitlement; changed material fact/set proof requires new evidence according to owning approval contract.

For Set purchase, reviewed evidence pins the exact composition and complete constituent identity set and preserves the constituent outcomes/evidence used for the reviewed composed result. An approved eligible Set had all required constituents ELIGIBLE at review time.

## ADR-0021 commitment layering

Canonical sequence is:

```text
Order Acceptance Decision Bundle (#330)
  -> Order Commitment Attempt
    -> Order Commitment Proof Set (#329)
      -> Accepted Order
```

#330 is pre-attempt. Any Assortment proof whose meaning requires one exact Order Commitment Attempt is excluded from #330 and belongs to the Attempt's Proof Set.

## Order Acceptance Decision Bundle (#330)

Per relevant constituent preserve prospective Assortment Decision Evidence at least:

- Purpose / Outcome;
- exact Assortment Purchase Constituent / Catalog Selection;
- trusted context and subject/group facts;
- immutable Boundary aggregate + complete applicability/admission/no-Boundary/conflict path when material;
- exact participating ordinary Bindings + Revisions and full material maximal Candidate set;
- relevant Membership/Catalog evidence;
- material Fact Currentness + Owner-Verifiable Set Completeness Evidence identity/meaning;
- whether commitment-time Assortment Confirmation/proof is required by the chosen commitment path.

For a Set line, #330 additionally pins exact Set Composition Revision and complete constituent identity set, preserves the constituent Decision Evidence actually established for the composed outcome, and records the composed Set outcome. It never flattens Set+component Candidates into one resolver set or invents sibling outcomes.

#330 does **not** preserve exact Assortment Commitment Confirmation identities, Order Commitment Attempt identity, Confirmation issuance/expiry or another attempt-bound proof.

Historical Bundle explains the prospective Assortment decision represented before Attempt creation; it does not reconstruct completeness from today's state.

## Order Commitment Gate and Proof Set (#329)

Before commit, #329 needs for each required Assortment Purchase Constituent that must support positive commitment:

- authoritative Current Assortment proof that passed all material fact/set completeness requirements; or
- usable Confirmation issued from such a proof and bound to one exact ordinary Candidate + exact constituent + exact Attempt + exact #330 Bundle/purchase meaning.

#329/trusted orchestration explicitly selects covered Candidate from each constituent's final-revalidated maximal ALLOW set; Assortment validates only.

When Confirmation is used, the Attempt's `Order Commitment Proof Set` preserves for each constituent proof at least:

- exact Confirmation identity/correlation;
- exact Assortment Purchase Constituent / Catalog Selection;
- exact covered Candidate = Binding+Revision;
- exact Order Commitment Attempt;
- binding to the exact unchanged #330 Bundle/purchase meaning;
- source Assortment Decision Evidence reference/meaning from the complete Current evaluation;
- issuance/expiry/validity information required by the owner contract.

Proof for another Attempt or constituent is not reusable even when Bundle hash is equal.

For Set purchase, **one Confirmation never covers the entire composition**. Complete bounded coverage requires a valid per-constituent Confirmation for every Set/component decision carried through the guarantee path, or authoritative Current proof for that constituent. No required constituent may be left uncovered for a positive Set commitment.

## Confirmation lifecycle

`Assortment Commitment Confirmation` is a bounded Assortment owner guarantee, not a cache token.

Canonical validity is:

```text
issued_at <= commitment_time < expires_at
```

with maximum 30 seconds.

Ordinary Assortment source changes after issuance do **not** revoke an unexpired exact-bound Confirmation. This includes Boundary Create/End/Replace, Binding lifecycle changes, Membership changes, relevant Catalog classification/ancestry changes and other Candidate/set changes that would alter a new Current PURCHASE evaluation.

Those changes immediately affect all new prospective evaluations and stale old ordinary Decision Evidence, while the earlier Confirmation remains usable for its exact bound constituent + Attempt + Bundle until expiry.

The covered Candidate must be Current/maximal ALLOW at issuance; it need not remain Current during the whole bounded validity window.

Binding mismatch is not revocation: another Attempt, Bundle, Candidate, constituent selection or materially different context is simply outside the Confirmation scope.

Events do not revoke Confirmation.

At expiry the proof is unusable. Expiry is never extended in place.

Renewal is a new Confirmation issuance from a new authoritative Current `PURCHASE=ELIGIBLE` constituent evaluation that passed the complete fact-currentness and set-completeness contract. The requested Candidate must again be in the maximal ALLOW set and the evaluation must remain compatible with the same exact constituent + Attempt + #330 Bundle/purchase meaning.

For Set purchase, renewal is per constituent proof. Renewing one Set/component Confirmation does not renew any sibling proof.

If fresh evaluation changes Bundle-contained Assortment evidence/meaning, same-Attempt renewal is not allowed; #331 replacement-Bundle/reconciliation semantics apply.

Overlapping valid Confirmation instances are permitted for the same unchanged Attempt+Bundle+constituent; Accepted Order preserves the exact proof instances actually used.

## Events and invalidation

Events may signal rebuild/refresh/invalidation but are never:

- ELIGIBLE/INELIGIBLE;
- Fact Currentness proof;
- Owner-Verifiable Set Completeness Evidence;
- proof that all prior changes were seen;
- Confirmation revocation authority.

For Listing/Search, known invalidation may make the Assortment Discovery Disclosure Contract no longer established for an affected projection entry/slice. That can remove affected disclosure until replacement state re-establishes coverage, but it still does not establish the new authoritative VISIBILITY outcome. Event silence is equally not Current proof, Confirmation authority or standalone disclosure guarantee.

## Information boundary

Ordinary consumer receives safe outcome/reason only. Protected Rule/Binding/Boundary/Membership/complete-set/business detail requires governed reads in exact scope.

Search/List omission or an internal Partial Assortment Discovery Result must not reveal protected policy details merely to explain why a Product is absent.

The existence of an internal Partial state is not automatically public information. Public disclosure of Partial or generic incomplete/degraded metadata is governed independently by the owning consumer surface's information-disclosure contract.

Without explicit public permission, Storefront/Search returns only safely includable Products and does not expose Partial indicator, omitted count, omitted identity or Assortment omission reason/path.

For Set denial, safe consumer explanation may identify that a required component blocks purchase without disclosing protected policy detail beyond authorization.

## Accepted history

Accepted Order preserves both layers used for successful commitment:

1. exact pre-attempt #330 Assortment source Decision Evidence, including exact Set Composition Revision, complete constituent identity set and the constituent evidence actually used when applicable; and
2. safe references/meaning for exact Assortment Confirmation instances in the accepted Order Commitment Proof Set when Confirmation path was used.

Later Rule/Binding/Boundary/Membership/Catalog/context/component/composition changes, expiry or later renewal never rewrite Accepted history.

## Children

- [ ] #700 `ASSORTMENT_VISIBILITY_EVALUATION_FOR_STOREFRONT_BROWSE`
- [ ] #701 `ASSORTMENT_BATCH_FILTER_CONTRACT_FOR_LISTING`
- [ ] #702 `ASSORTMENT_EXACT_PURCHASE_ELIGIBILITY_EVALUATION`
- [ ] #703 `ASSORTMENT_CART_CONSUMER_CONTRACT`
- [ ] #704 `ASSORTMENT_CHECKOUT_CONSUMER_CONTRACT`
- [ ] #705 `ASSORTMENT_PURCHASE_PROPOSAL_AND_APPROVAL_EVIDENCE`
- [ ] #706 `ASSORTMENT_ORDER_ACCEPTANCE_DECISION_BUNDLE_CONTRIBUTION`
- [ ] #707 `ASSORTMENT_FINAL_ORDER_COMMITMENT_REVALIDATION`
- [ ] #708 `ASSORTMENT_COMMERCE_SEARCH_PROJECTION`
- [ ] #709 `ASSORTMENT_EVENTS_AND_INVALIDATION`
- [ ] #710 `ASSORTMENT_SEARCH_PROJECTION_IS_NOT_AUTHORITY`
- [ ] #711 `ASSORTMENT_ABSENCE_OR_DELAY_OF_EVENT_IS_NOT_CURRENT_PROOF`

## Acceptance

Consumers share one admission→ordinary-resolution model and one currentness/set-completeness contract; `Assortment Purchase Constituent` is the canonical one-selection PURCHASE evaluation unit; Set PURCHASE uses a Catalog-pinned complete constituent identity set with independent constituent decisions plus conjunctive outcome composition and cannot bypass a required component restriction; authoritative deny may short-circuit without fabricated sibling outcomes; Listing/Search is non-authoritative and derived inclusion is governed by the Assortment Discovery Disclosure Contract, localized known omission is represented internally by Partial Assortment Discovery Result, non-Partial never implies canonical completeness, internal Partial is not automatically public response metadata, and cross-context reuse requires Assortment Discovery Disclosure Equivalence; Search/Cart/Approval/events never create alternative Assortment authority; #330 preserves exact pre-attempt constituent evidence but no Attempt-bound Confirmations; #329 Proof Set carries exact per-constituent Confirmation/Candidate/Attempt proofs when used; one Confirmation never silently covers multiple Set constituents; ordinary source changes do not revoke unexpired exact-bound Confirmation; expiry is `[issued_at, expires_at)`; renewal is new complete Current issuance per constituent; Accepted Order preserves exact Bundle + exact proof instances; event/cache/transport completeness never substitutes owner-verifiable business completeness.