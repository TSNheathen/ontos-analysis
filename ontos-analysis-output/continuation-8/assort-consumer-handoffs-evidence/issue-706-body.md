Parent: #627
Umbrella: #620

# Assortment Contribution to Order Acceptance Decision Bundle

ADR-0021 boundary: #330 is the immutable **pre-attempt** `Order Acceptance Decision Bundle`. Any Assortment proof whose meaning requires one exact `Order Commitment Attempt` belongs to #329's `Order Commitment Proof Set`, not to #330.

## Assortment contribution to pre-attempt Bundle (#330)

#330 stores Assortment-owned per-line prospective Decision Evidence without acquiring ownership of Assortment semantics/currentness.

For each relevant `Assortment Purchase Constituent` preserve at least:

- Decision Purpose / Outcome;
- exact Assortment Purchase Constituent / Catalog Selection evidence;
- trusted Commerce context;
- Guest Purchase Context / Purchasing Subject;
- relevant Commerce Customer Group Membership facts;
- exact immutable Closed Assortment Boundary identity + subject/Purpose/Commercial Scope + complete Admission Set + lifecycle when material;
- exact Boundary applicability path: authoritative no-Boundary, unique maximal admission/exclusion, or Boundary conflict;
- exact participating Applicability Bindings + lifecycle evidence when ordinary resolution occurred;
- exact immutable Rule Revisions;
- full material participating/maximal ordinary Candidate set when ordinary resolution occurred;
- material Catalog classification/ancestry evidence when relevant;
- material Fact Currentness Evidence;
- material `Owner-Verifiable Set Completeness Evidence` identities/meaning required by the successful validated prospective evaluation;
- declaration that commitment-time Assortment proof/Confirmation is required when the commitment contract chooses that path.

Valid Boundary exclusion does not fabricate Binding+Revision winner.

## Set Product contribution

For a Set Product line, #330 also preserves:

- the exact pinned `Set Composition Revision`;
- the complete required `Assortment Purchase Constituent` identity set: top-level Set selection + every required exact non-set component selection;
- the independently resolved PURCHASE Decision Evidence for the constituents actually evaluated to establish the composed outcome;
- the composed Set outcome.

Canonical composition is:

```text
any constituent INELIGIBLE -> Set INELIGIBLE
no constituent INELIGIBLE + any constituent INDETERMINATE -> Set INDETERMINATE
all constituents ELIGIBLE -> Set ELIGIBLE
```

The Bundle must not flatten Set and component Candidates into one resolver set. Every evaluated constituent retains its own Boundary path and ordinary Candidate evidence. An authoritative constituent INELIGIBLE may short-circuit evaluation; #330 must not fabricate outcomes/evidence for siblings that were not evaluated because the conjunction was already proven false.

The pre-attempt Bundle does **not** contain:

- `Assortment Commitment Confirmation` identity;
- `Order Commitment Attempt` identity;
- Confirmation issuance/expiry;
- any other proof whose business meaning requires the exact Attempt.

Those facts do not yet belong to the pre-attempt purchase representation and are excluded from #330 canonicalization/hash under ADR-0021.

## Evidence semantics inside #330

Bundle preserves enough prospective evidence to explain why the Assortment set claims used to define the **prospective purchase meaning represented by #330** were authoritative at the validated evaluation time, including according to materiality:

- complete Boundary applicability/no-Boundary/conflict claim;
- complete Membership state used for Group applicability;
- complete ordinary Candidate-producing state;
- complete material Catalog classification/ancestry state.

“Full Candidate set” means material set proven complete for one constituent validated evaluation, not merely all rows returned by one query and not a merged Set+component pool.

The Bundle need not expose an owner's internal token/database mechanism; it preserves owner-verifiable evidence identity/meaning sufficient to identify and historically explain the prospective decision represented by #330.

## Per-line semantics

Bundle must not flatten or conflate:

- Boundary exclusion;
- Boundary conflict or unproven completeness;
- ordinary resolved DENY;
- ordinary ALLOW after admission/no-Boundary;
- Missing Configuration proven over complete ordinary state;
- dependency/currentness uncertainty from incomplete material state;
- Set-level result versus required component constituent results;
- `Assortment Purchase Constituent` versus `Assortment Candidate`.

Boundary admission and Set Completeness Evidence are not ALLOW, Assortment Candidate or entitlement.

## Assortment contribution to Order Commitment Proof Set (#329)

When #329 uses `Assortment Commitment Confirmation`, the Confirmation is acquired only **after** the exact `Order Commitment Attempt` exists and is permanently bound to the exact #330 Bundle hash/version.

The Attempt's `Order Commitment Proof Set` preserves each exact Assortment attempt-bound proof, including:

- Confirmation identity/correlation;
- one exact covered Candidate = Binding+Revision;
- one exact covered Assortment Purchase Constituent / Catalog Selection whose positive PURCHASE decision produced that Candidate;
- exact Order Commitment Attempt;
- exact #330 Bundle identity/hash/version or equivalent binding to the unchanged purchase meaning;
- exact source Assortment Decision Evidence reference/meaning from the complete Current constituent evaluation, including material Boundary/Membership/Candidate/Catalog proof basis;
- proof #329 explicitly requested the covered Candidate from the same validated maximal ALLOW set;
- evidence Assortment validated rather than chose/substituted the Candidate;
- issuance time and expiry/validity boundary;
- owner status needed by #329 to decide whether this proof is still acceptable.

If several maximal same-effect ALLOW Candidates supported one constituent ELIGIBLE result, #330 retains the full material maximal Candidate set while one Confirmation covers exactly one caller-selected/Assortment-validated Candidate.

For Set purchase, one Confirmation does **not** cover the entire Set composition. When the bounded Confirmation path is used, the Proof Set carries one exact Confirmation per required Set/component constituent that is not instead proven Current at the commitment boundary. All such proofs bind to the same Attempt + Bundle while retaining their own constituent/Candidate identity.

A Confirmation for another Attempt or another Assortment Purchase Constituent is not reusable even when the underlying #330 Bundle hash is the same.

## Bounded guarantee

Once correctly issued, an unexpired Confirmation remains usable for its exact bound Assortment Purchase Constituent + Attempt + Bundle/purchase meaning even when ordinary Assortment source state changes after issuance.

This includes Boundary Create/End/Replace, Binding lifecycle changes, Membership changes, relevant Catalog classification/ancestry changes and other Candidate/set changes that would alter a new Current Assortment decision.

Such changes stale the prospective source Decision Evidence for any new evaluation, but they do not revoke the existing Confirmation.

The covered Candidate must have been Current/maximal ALLOW at issuance; it need not remain Current for the whole validity window.

Binding mismatch is not revocation. Different Attempt, Bundle, Candidate, constituent or materially different context simply falls outside the Confirmation scope.

## Expiry and renewal

Confirmation validity is `[issued_at, expires_at)` and never exceeds 30 seconds.

At expiry the proof becomes unusable. Its expiry is never mutated or extended in place.

Renewal/revalidation is a **new Confirmation issuance** with new identity, issuance time and expiry. It requires a new Current constituent PURCHASE evaluation that again passes the complete fact-currentness and set-completeness contract, again resolves `ELIGIBLE`, again contains the requested Candidate in the maximal ALLOW set and remains compatible with the same exact constituent + Attempt + #330 Bundle/purchase meaning.

For Set purchase, renewal is per constituent proof. Renewal of one Set/component Confirmation never renews or substitutes another constituent Confirmation.

If fresh evaluation changes Bundle-contained Assortment evidence/meaning, same-Attempt renewal is not allowed; the proper #330/#331 replacement-Bundle path applies.

Several valid Confirmation instances may overlap for the same unchanged Attempt+Bundle+constituent. The successful Order preserves the exact instances actually accepted.

## Source-change versus commitment race

A relevant source change after issuance but before commitment does not itself invalidate the Confirmation.

#329 may accept each proof when its identity/authenticity is verifiable, exact constituent/Attempt/Bundle binding matches and commitment occurs strictly before expiry. Other mandatory gates may independently reject commitment.

Events do not revoke Confirmation.

## Accepted history

Successful Order preserves both:

1. the exact pre-attempt #330 Assortment Decision Evidence that identified the prospective purchase meaning, including pinned Set composition, complete constituent identity set and the constituent evidence actually established when applicable; and
2. safe references/meaning for the exact Assortment Confirmation instances in the accepted `Order Commitment Proof Set` when that path was used.

Later Boundary End/replacement, Membership, Binding/Revision, Catalog classification, component/composition change, expiry or later renewal never rewrite either historical layer.

## Information boundary

Historical Bundle/Proof Set preserves safe references/evidence according to #329/#330 and governed information rules; it does not require copying protected owner internals or full source databases.

## Acceptance

#330 receives exact immutable Boundary path, Membership/Catalog evidence, full material ordinary Candidate set and canonical Fact Currentness + Owner-Verifiable Set Completeness evidence, with **no Attempt-bound Confirmation content**; `Assortment Purchase Constituent` is the one-selection evaluation unit and never a synonym for Candidate; Set lines pin the complete constituent identity set and preserve only constituent outcomes/evidence actually established; #329 Proof Set carries exact per-constituent Confirmation/Candidate/Attempt proofs when Confirmation path is used; one Confirmation never silently covers multiple Set constituents; ordinary source changes do not revoke an unexpired exact-bound Confirmation; expiry is `[issued_at, expires_at)`; renewal is new complete Current issuance per constituent; Bundle-changing evidence follows #331; Accepted Order preserves both layers.