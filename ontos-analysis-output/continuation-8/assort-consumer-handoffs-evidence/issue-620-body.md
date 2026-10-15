# P1 Assortment

**Aktuální sjednocená business specifikace.** Standalone root / umbrella issue pro B09 Assortment.

## Canonical purpose

`Assortment` je Commerce Business Policy capability, která pro explicitní Decision Purpose (`VISIBILITY` nebo `PURCHASE`) rozhoduje obchodní eligibility podporovaného Catalog targetu v trusted Current Commerce contextu.

Top-level `Assortment Decision Outcome` je právě jeden z:

- `ELIGIBLE`;
- `INELIGIBLE`;
- `INDETERMINATE`.

Assortment není Catalog lifecycle/readiness, Permission, Pricing, Inventory, Availability, routing/publication, Payment, Approval ani Order acceptance.

## Decision purposes and Catalog coverage

### VISIBILITY

Product-level. Supported coverage/selectors: `ALL`, `CATEGORY`, `PRODUCT`.

### PURCHASE

Každá `Assortment Purchase Constituent` evaluation hodnotí právě jeden exact `Catalog Selection`. Non-Set purchase má právě jeden constituent: top-level selection. Set Product purchase má top-level Set constituent plus každý required exact non-set component constituent z pinned `Set Composition Revision`.

Supported coverage/selectors pro každý constituent: `ALL`, `CATEGORY`, `PRODUCT`, `VARIANT`, `PACKAGE_OPTION`.

`Assortment Purchase Constituent` je pouze jednotka nezávislé PURCHASE evaluace. Není to `Assortment Candidate`, nový Catalog resource ani další selector. Všechny constituent evaluations jednoho Set purchase používají stejný Purchasing Subject/Guest Purchase Context a stejný trusted Commerce Purchasing Context.

`PRODUCER` / Manufacturer / Brand není Launch selector/coverage kind. VISIBILITY a PURCHASE jsou independent purposes.

## Set Product PURCHASE composition

Set Product cannot bypass Assortment restrictions on its required components.

For one Set purchase, Assortment independently resolves:

1. the top-level Set `Assortment Purchase Constituent`; and
2. every required exact non-set component `Assortment Purchase Constituent` from the pinned Set Composition Revision.

Each constituent uses the ordinary canonical contract independently: its own complete Closed Boundary applicability/admission/no-Boundary path, ordinary Candidate-producing state, currentness/completeness evidence and typed outcome. Component Candidates are never inserted into the Set resolver and Set Candidates are never inserted into component resolution.

The complete constituent identity set comes from the pinned Catalog composition. Evaluation may stop once one constituent authoritatively proves the conjunction false by `INELIGIBLE`; unevaluated siblings are not assigned fabricated outcomes. `ELIGIBLE` still requires authoritative `ELIGIBLE` for every required constituent.

The composed Set outcome is conjunctive:

```text
any authoritative constituent INELIGIBLE
  -> Set PURCHASE = INELIGIBLE

no constituent INELIGIBLE,
but at least one required constituent INDETERMINATE
  -> Set PURCHASE = INDETERMINATE

Set itself and every required component ELIGIBLE
  -> Set PURCHASE = ELIGIBLE
```

This is typed-outcome composition, not a new selector, specificity axis, effect priority or DENY-overrides rule.

A Closed PURCHASE Boundary admitting the Set does not imply admission of required components. A required component excluded by its own applicable Boundary makes the Set purchase INELIGIBLE. Conversely, eligible components cannot override an ineligible Set selection.

VISIBILITY remains Product-level and does not automatically traverse component visibility.

## Ordinary Rule model

### Assortment Stable Rule

Durable governance/audit lineage only. Nemá resolver meaning ani implicitní Current/latest Revision.

### Assortment Rule Revision

Immutable, time-neutral exact ordinary policy meaning:

- Decision Purpose;
- `ALLOW` / `DENY` Effect;
- exactly one supported Catalog Selector + target.

Nemá Commercial Scope ani Effective Period.

### Assortment Applicability Binding

Immutable ordinary applicability fact, který pinuje one exact Rule Revision a vlastní:

- Binding kind: `SHARED`, `COMMERCE_CUSTOMER_GROUP`, `SUBJECT`;
- exact audience target when applicable;
- exact Assortment Commercial Scope;
- effective lifecycle;
- provenance/audit evidence.

`Assortment Subject Assignment` není canonical resource.

## Closed Assortment Boundary

Pro exact identified `Commerce Retail Customer Profile` nebo `Counterparty` může být applicable purpose-specific `Closed Assortment Boundary`.

Boundary je immutable first-class managed Assortment business fact. Jeden Boundary obsahuje jeden complete meaning:

- exact identified subject;
- exact Decision Purpose;
- exact Assortment Commercial Scope;
- one complete `Closed Assortment Admission Set`;
- own effective lifecycle;
- provenance / Principal / reason / idempotency evidence.

Admission Set je úplný business statement jednoho Boundary aggregate. Jednotlivé admission entries nejsou independently-current policy resources, Rules ani Candidates.

Boundary není Rule Revision, Binding, Binding kind, ALLOW/DENY Effect ani specificity rank. `SUBJECT ALL=DENY + ALLOW` není Boundary.

### Admission semantics

- non-admitted target → authoritative `INELIGIBLE` před ordinary resolverem;
- admitted target → ordinary Assortment Resolution pokračuje;
- admission sama není `ALLOW`, `ELIGIBLE` ani entitlement;
- outside SHARED/GROUP ALLOW non-admitted target neotevře.

Empty Admission Set je validní explicitní meaning „nic není admitted“. Explicit ALL coverage je validní meaning a není equivalent absence Boundary.

Launch Closed Boundary targetuje pouze exact identified subject; Guest/group-level closure se tímto nezavádí.

For Set PURCHASE, Boundary admission is evaluated independently for every Assortment Purchase Constituent.

## Assortment Commercial Scope

Ordinary Binding i Closed Boundary používají stejné scope dimensions:

- Selling Legal Entity;
- Channel;
- optional Commerce Market;
- optional Storefront.

Partial order:

```text
        Market + Storefront
          /             \
       Market         Storefront
          \             /
           SLE + Channel
```

Market-only a Storefront-only jsou incomparable.

## Closed Boundary applicability/maximality

Před ordinary resolution se pro identified subject určí **complete material applicable Boundary set** pro exact Purpose/context.

- authoritative complete set empty → ordinary resolution;
- one unique maximal → jeho complete Admission Set supplies admission meaning;
- strictly narrower Boundary replaces broader admission meaning;
- Admission Sets se nikdy neunionují/intersectují;
- complete maximal set s distinct equal/incomparable Boundaries → `Closed Assortment Boundary Configuration Conflict` → `INDETERMINATE`.

Zero/one/two returned Boundaries bez owner-verifiable set completeness neprokazují no-Boundary/unique-maximal/conflict. ID, timestamp, persistence/event/import order ani DENY-for-safety nejsou tie-breakers.

For Set PURCHASE, this contract runs independently for every Assortment Purchase Constituent.

## Lifecycle

### Binding

```text
Create Binding(effective_from)
End Binding(effective_at) [optional]
```

Material applicability change = atomic `End(old,T)+Create(new,T)`.

### Closed Boundary

```text
Create Boundary(effective_from)
End Boundary(effective_at) [optional]
```

Boundary meaning je immutable. Material změna subjectu, Purpose, Commercial Scope nebo complete Admission Setu = atomic `End(old,T)+Create(new,T)`.

No partial replacement/open-assortment gap. Later replacement nepřepisuje historical Boundary meaning.

## Ordinary deterministic resolution

Po authoritative no-Boundary nebo successful admission:

```text
Assortment Candidate = Current Applicable Binding + exact immutable Rule Revision
```

Ordinary precedence:

1. Catalog specificity;
2. Binding Commercial Scope specificity;
3. Binding subject specificity;
4. equal-rank effect conflict.

Catalog: `ALL < CATEGORY < PRODUCT < VARIANT < PACKAGE_OPTION`.

Subject: `SHARED < COMMERCE_CUSTOMER_GROUP < SUBJECT` only after higher axes.

Higher-axis incomparability cannot be broken by lower axes. Several maximal same-effect Candidates support same outcome; opposing maximal effects → `Assortment Configuration Conflict` → `INDETERMINATE`. No universal deny-overrides/allow-overrides.

Closed Boundary does not change ordinary precedence after admission.

For Set purchase, this resolver runs independently per Assortment Purchase Constituent. Candidate sets are never merged across constituent selections.

## Fact Currentness versus Set Completeness

Authoritative Current decision rozlišuje:

### Fact Currentness Evidence

Owner-verifiable proof, že exact material fact použitý evaluation je stále Current.

### `Owner-Verifiable Set Completeness Evidence`

Owner-verifiable proof, že pro exact decision-relevant predicate/scope observed set obsahuje všechny Current facts, jejichž přítomnost nebo nepřítomnost může změnit decision.

Canonical invariant:

```text
all returned facts are Current
!=
all material facts were returned
```

Set Completeness je required pro každý material set-valued input, podle relevance zejména:

- applicable Closed Boundary set;
- Commerce Customer Group Membership set;
- ordinary Binding / Candidate-producing applicability set;
- material Catalog classification/ancestry set;
- další analogous material owner sets.

Completeness chrání positive i negative claims:

- empty returned set ≠ authoritative absence;
- one returned Boundary ≠ unique maximal;
- returned ALLOW Candidates ≠ ELIGIBLE, pokud unseen Candidate může změnit resolution;
- zero Candidates ≠ Missing Configuration bez complete relevant state.

Proof může být exact-predicate scoped nebo safely broader, pokud owner garantuje invalidation při každé změně schopné změnit exact predicate. Canonical contract nevyžaduje global owner snapshot.

Final page, `has_more=false`, successful query, row count, cache state, timestamp ani event silence nejsou business set-completeness proof.

For Set ELIGIBLE, every required constituent must independently satisfy the applicable Fact Currentness and Set Completeness contract.

## Currentness and retry

Před authoritative `ELIGIBLE` nebo `INELIGIBLE` se final-revalidují všechny material:

- Fact Currentness Evidence;
- Owner-Verifiable Set Completeness Evidence.

Changed material fact/set proof → discard affected attempt + bounded retry. Retry znovu provede Boundary applicability/admission i ordinary Candidate resolution; old/new sets se nemergují a previous winner/maximal set se nereuse.

For Set purchase, changed proof invalidates the affected constituent decision. Set ELIGIBLE is publishable only when all required constituents are authoritative. Persistent inability to establish one constituent yields Set INDETERMINATE unless another constituent already proves authoritative INELIGIBLE.

Unknown completeness není empty set, no-match, Missing Configuration, ALLOW, DENY ani INELIGIBLE-for-safety.

## Subject and Actor context

Canonical context distinguishes:

- `Guest Purchase Context`;
- identified `Purchasing Subject`;
- exact Profile/Counterparty individual target;
- Current Commerce Customer Group Membership input;
- `Principal` as Actor/authorization identity.

Guest is not Purchasing Subject. Principal is not commercial subject.

Ordinary individual ALLOW/DENY applicability uses exact Profile/Counterparty `SUBJECT` Binding. Proven true closed individual assortment uses a separate `Closed Assortment Boundary`; Principal/account identity never implies either mechanism.

## Decision Evidence

Decision Evidence preserves actual validated path:

- exact purpose/target/context/subject;
- exact immutable Boundary aggregate + lifecycle + complete applicability/maximality/admission/exclusion/conflict path when relevant;
- authoritative no-Boundary evidence where applicable;
- material Membership/Catalog evidence and relevant Set Completeness Evidence;
- exact participating Bindings + immutable Rule Revisions and full material maximal ordinary Candidate set when ordinary resolution occurs;
- trusted operation time;
- identities/meaning of material Fact Currentness + Set Completeness Evidence.

For Set PURCHASE, Decision Evidence also preserves exact pinned Set Composition Revision, the complete required Assortment Purchase Constituent identity set, the constituent outcomes/evidence actually established to explain the composed result, and the composed Set outcome. It never fabricates outcomes for unevaluated siblings or one merged Set+component Candidate set.

Historical evidence reflects successful validated attempt; later facts/set members/component/composition changes do not rewrite it.

## Assortment Commitment Confirmation

Assortment may issue Confirmation only from one Current `PURCHASE=ELIGIBLE` constituent decision that passed all material fact+set completeness requirements, Boundary admission/no-Boundary proof and ordinary resolution.

One Confirmation covers one exact ordinary `Assortment Candidate` = Binding+Revision, one exact Assortment Purchase Constituent, one exact Order Commitment Attempt and one exact #330 Bundle/purchase meaning. Boundary admission and Set Completeness Evidence are source Decision Evidence, not Candidate.

#329/trusted orchestration explicitly selects one Candidate from that constituent's final-revalidated maximal ALLOW set; Assortment validates it and never chooses/substitutes a technical winner.

For Set purchase, one Confirmation does **not** cover the entire Set composition. Every required Set/component constituent carried through the bounded guarantee path has its own selected Candidate and Confirmation under the same Attempt + Bundle. #329 may instead establish authoritative Current proof for a constituent; no required constituent may be left uncovered.

Confirmation is a bounded owner guarantee, not a cache token.

Canonical validity is:

```text
issued_at <= commitment_time < expires_at
```

with maximum 30 seconds.

Ordinary Assortment source changes after issuance do **not** revoke an unexpired exact-bound Confirmation. This includes Boundary Create/End/Replace, Binding lifecycle changes, Membership changes, relevant Catalog classification/ancestry changes and other Candidate/set changes that would alter a new Current PURCHASE evaluation.

Those changes immediately stale ordinary prospective Decision Evidence and affect all new Current evaluations, while the earlier Confirmation remains usable for its exact bound constituent + Attempt + Bundle until expiry.

Covered Candidate must be Current/maximal ALLOW at issuance; it need not remain Current for the whole validity window.

Binding mismatch is not revocation: another Attempt, Bundle, Candidate, constituent selection or materially different context is simply outside the Confirmation scope.

At expiry the proof becomes unusable. Expiry is never extended in place.

Renewal is new Confirmation issuance from a new authoritative Current `PURCHASE=ELIGIBLE` constituent evaluation that passed the complete fact-currentness and set-completeness contract. The requested Candidate must again be maximal ALLOW and the evaluation must remain compatible with the same exact Attempt + #330 Bundle/purchase meaning. For Set purchase, each constituent proof renews independently. If fresh evaluation changes Bundle-contained Assortment evidence/meaning, same-Attempt renewal is not permitted; #331 replacement-Bundle/reconciliation semantics apply.

Events do not revoke Confirmation. Launch Assortment has no emergency/manual Confirmation revocation; zero-stale hard stop belongs to another mandatory commitment gate. A valid Confirmation never forces Order commitment because other #329 gates remain independent.

## ADR-0021 commitment layering

Canonical commitment layering is:

```text
Order Acceptance Decision Bundle (#330)
  -> Order Commitment Attempt
    -> Order Commitment Proof Set (#329)
      -> Accepted Order
```

#330 is pre-attempt and preserves prospective Assortment Decision Evidence needed to identify the exact purchase meaning. For Set lines this includes Set+required-component constituent evidence and the composed outcome. Any proof whose meaning requires one exact Order Commitment Attempt is excluded from #330.

Therefore `Assortment Commitment Confirmation`, exact Attempt identity and Confirmation issuance/expiry live in #329's `Order Commitment Proof Set`, not in #330 or its hash. For a Set, the Proof Set may contain multiple Assortment Confirmations, one per required constituent using the bounded path. Accepted Order preserves safe references/meaning for both the exact pre-attempt Bundle evidence and the exact Confirmation instances used at commitment.

## Administration and Permissions

### Actions

Ordinary:

- Create Rule;
- Create Rule Revision;
- Retire Rule;
- Create Applicability Binding;
- End Applicability Binding;
- Replace Applicability Binding atomically.

Closed Boundary:

- Create Closed Assortment Boundary;
- End Closed Assortment Boundary;
- Replace Closed Assortment Boundary atomically.

### Permissions

- `assortment.configuration.read`;
- `assortment.decision.explain`;
- `assortment.rule.create`;
- `assortment.rule.revision.create`;
- `assortment.rule.retire`;
- `assortment.binding.create`;
- `assortment.binding.end`;
- `assortment.boundary.create`;
- `assortment.boundary.end`.

No boundary.replace super-Permission. Replace requires exact `boundary.end(old)` + `boundary.create(new)` authority.

Boundary Create authorization covers exact Tenant + subject + Purpose + Commercial Scope + complete proposed Admission Set policy scope. Binding/Rule/Buyer/Catalog/Counterparty Access Admin authority Boundary management neimplikuje.

Generic PATCH/direct DB/Reconciliation write bypass is forbidden.

## Listing/Search disclosure safety

`Assortment Search Projection` is derived discovery support, not canonical Assortment authority. Product inclusion is nevertheless disclosure and is governed by the Assortment-owned `Assortment Discovery Disclosure Contract` for the exact request context.

Canonical rule:

```text
Disclosure Contract establishes safe inclusion
  -> Product may be included

Disclosure Contract cannot establish safe inclusion
  -> Product is omitted
```

The Disclosure Contract is a one-way conservative allowance for derived exposure. It is not a fourth Assortment outcome, does not create `VISIBILITY=ELIGIBLE`, and must not be invented or broadened locally by Search/List consumers.

Omission is not `VISIBILITY=INELIGIBLE`, does not create DENY and is not authoritative Assortment Decision Evidence. Temporary false-negative omission is acceptable when safe inclusion cannot be established; uncertainty-driven false-positive disclosure is not.

Known invalidation ends use of an affected old positive projection entry until the Discovery Disclosure Contract is established again for replacement state. Event silence, cache TTL/age, projection timestamp/revision/hash, final indexing state or pagination do not by themselves establish continued disclosure safety.

### Partial Assortment Discovery Result

Known localized loss of disclosure coverage may internally retain the remaining covered Products as a `Partial Assortment Discovery Result`.

Partial means known omission within the requested discovery scope. It is an Assortment-owned internal discovery/result-set state, not automatically public response metadata. It does not claim canonical visibility completeness.

The inverse inference is forbidden as well: absence of internal Partial or absence of a public Partial/degradation indicator never upgrades a Search/List projection to a complete canonical visible-Product set or Owner-Verifiable Set Completeness Evidence.

If no Product in the requested discovery scope has safe inclusion coverage, an empty internal Partial Assortment Discovery Result is valid without claiming all Products are INELIGIBLE.

Public representation of Partial or generic incomplete/degraded metadata is governed by the owning Storefront/Search surface's information-disclosure contract. Unless explicitly permitted there, the public response returns only safely includable Products and does not expose Partial indicator, omitted Product count, omitted Product identity or Assortment omission reason/path. That public information contract may restrict metadata exposure but cannot broaden Product inclusion beyond the Discovery Disclosure Contract.

### Assortment Discovery Disclosure Equivalence

Cross-context projection reuse requires `Assortment Discovery Disclosure Equivalence` established by the Assortment-owned Disclosure Contract for the exact Product/request context.

A broader shared/Guest projection must not refill an uncertain narrower SUBJECT/GROUP/Boundary-sensitive result without that Equivalence. Tenant/Product/cache-key similarity is not enough.

Protected Product detail always performs authoritative Current VISIBILITY. Earlier Search/List inclusion creates no entitlement to detail or PURCHASE.

## Consumers

- Detail/direct access uses authoritative Current VISIBILITY with all material fact-currentness and set-completeness proofs.
- Listing/Search may use `Assortment Search Projection` only under the exact-context `Assortment Discovery Disclosure Contract`; uncovered entries are omitted, known localized omission may exist internally as `Partial Assortment Discovery Result`, non-Partial/no-public-indicator never implies canonical completeness, public Partial/degradation metadata requires explicit permission from the consumer-surface information contract, and cross-context reuse requires `Assortment Discovery Disclosure Equivalence`.
- Cart stored result is not entitlement.
- Checkout uses Current exact PURCHASE with complete material fact/set proof or usable bounded Confirmation coverage.
- Set Checkout requires Assortment coverage for the Set and every required exact component constituent; top-level Set ELIGIBLE alone is insufficient.
- Approval preserves reviewed evidence but not future entitlement; Set approval evidence preserves exact composition and constituent Assortment decisions.
- #330 preserves exact **pre-attempt** Boundary + currentness/completeness + ordinary Candidate Decision Evidence; for Set lines it preserves exact composition and independent constituent evidence; it never embeds Attempt-bound Confirmation/Attempt/issuance/expiry.
- #329 owns the exact Order Commitment Attempt and `Order Commitment Proof Set`; when Assortment Confirmation is used, that Proof Set preserves exact per-constituent Confirmation + covered Candidate + Attempt + validity metadata/source-evidence binding.
- One Confirmation never implicitly covers multiple Set/component constituents.
- Ordinary source changes after issuance do not revoke an unexpired exact-bound Confirmation; new prospective decisions use changed Current state.
- Expiry is terminal for that proof instance; renewal is new complete Current issuance per constituent, not expiry mutation.
- Accepted Order preserves the exact #330 Bundle plus safe references/meaning for the exact Confirmation instances in the Proof Set used.

## Migration and Reconciliation

Legacy behavior is classified `RETAIN` / `TRANSFORM` / `RETIRE` / `UNRESOLVED`.

Ordinary behavior transforms to Rule+Binding model. Proven true closed per-subject behavior may `TRANSFORM` to one immutable complete Closed Boundary if exact meaning is proven.

Migration/cutover must also demonstrate the Currentness/Set Completeness contract, Set/component PURCHASE composition, `Assortment Discovery Disclosure Contract`, internal `Partial Assortment Discovery Result` semantics, public information boundary for Partial/degradation metadata and `Assortment Discovery Disclosure Equivalence` for Launch-critical journeys. Raw row parity, index completeness or pagination completion is insufficient.

## Accepted history

Later Rule Revision, Binding lifecycle, Boundary replacement/end, Membership, Catalog, component/composition or context change never rewrites Accepted Order, historical Decision Evidence or the Confirmation proof instances already used by a committed Order. Repeat Order is a new Current purchase.

## Children

- [ ] #621 `ASSORTMENT_DECISION_MODEL`
- [ ] #622 `ASSORTMENT_SCOPE_AND_SELECTORS`
- [ ] #623 `ASSORTMENT_SUBJECT_TARGETING`
- [ ] #624 `ASSORTMENT_RESOLUTION`
- [ ] #625 `ASSORTMENT_RULE_AND_BINDING_LIFECYCLE`
- [ ] #626 `ASSORTMENT_RESOLUTION_EVIDENCE_AND_CURRENTNESS`
- [ ] #627 `ASSORTMENT_PUBLIC_CONTRACTS_AND_CONSUMERS`
- [ ] #628 `ASSORTMENT_ADMINISTRATION_AND_PERMISSIONS`
- [ ] #629 `ASSORTMENT_MIGRATION_AND_RECONCILIATION`

## Completion condition

B09 root is internally consistent when descendants use: immutable complete Closed Boundary aggregate; ordinary individual `SUBJECT` applicability kept separate from true closed Boundary semantics; unique-maximal Boundary scope semantics; unchanged ordinary Catalog-first resolver after admission; separate Fact Currentness and Owner-Verifiable Set Completeness Evidence for every material set-valued input; complete positive/negative claims; full bounded retry on changed proof; exact `Assortment Purchase Constituent` vocabulary with conjunctive Set PURCHASE composition over independently resolved Set + required component selections without merged Candidate sets; Create/End/atomic Replace + boundary permissions; explicit per-constituent Confirmation Candidate Selection; bounded non-revocable Confirmation guarantee with validity `[issued_at, expires_at)` and max 30s; renewal as new complete Current issuance per constituent; ADR-0021 pre-attempt Bundle versus attempt-bound Proof Set layering; Assortment-owned Discovery Disclosure Contract for derived Listing/Search, internal Partial Assortment Discovery Result for known omission with non-Partial/no-public-indicator≠canonical-complete, information-safe public exposure of Partial/degradation metadata only when the public consumer contract permits it, Assortment Discovery Disclosure Equivalence for cross-context reuse; and no legacy/privileged/currentness shortcut.