Parent: #620

# Assortment Resolution

**Aktuální sjednocená specifikace.** Resolver je deterministický business contract pro jeden exact `VISIBILITY` request nebo jeden exact `Assortment Purchase Constituent` request. Technical order nikdy není business precedence a returned rows nejsou automaticky complete business state.

## Ordinary Candidate model

Ordinary resolver candidate je právě jeden pár:

```text
(Current Applicable Assortment Applicability Binding,
 exact immutable Assortment Rule Revision)
```

Rule Revision dodává Decision Purpose, `ALLOW` / `DENY` Effect a Catalog Selector + target. Binding dodává `Assortment Commercial Scope`, Binding kind (`SHARED`, `COMMERCE_CUSTOMER_GROUP`, `SUBJECT`), exact audience target a Effective applicability odvozenou z Binding lifecycle facts.

Stable Rule samo resolver candidate nikdy není a resolver nikdy nevybírá „latest/current Revision“ Stable Rule.

## Closed Assortment Boundary model

Pro exact identified `Commerce Retail Customer Profile` nebo `Counterparty` může být applicable purpose-specific `Closed Assortment Boundary`.

Boundary je immutable first-class Assortment fact s complete meaning:

- exact identified subject;
- exact Decision Purpose;
- exact `Assortment Commercial Scope`;
- complete `Closed Assortment Admission Set`;
- own effective lifecycle.

Admission Set je úplný meaning jednoho Boundary aggregate; jeho entries nejsou independently-current policy rows ani ordinary Candidates.

## Applicable Boundary resolution

Před ordinary resolution se určí **complete material applicable Boundary set** pro exact subject/Purpose/trusted context.

Boundary Commercial Scope používá partial order:

```text
        Market + Storefront
          /             \
       Market         Storefront
          \             /
           SLE + Channel
```

Platí:

1. authoritative complete set je empty → ordinary resolution;
2. one unique maximal Boundary → jeho complete Admission Set supplies admission meaning;
3. strictly narrower Boundary nahrazuje broader Boundary pro admission;
4. Admission Sets se neunionují/intersectují;
5. complete maximal set obsahuje distinct equal/incomparable Boundaries → `Closed Assortment Boundary Configuration Conflict` → `INDETERMINATE`.

Observing zero/one/two Boundaries bez `Owner-Verifiable Set Completeness Evidence` neprokazuje no-Boundary, unique maximal ani complete conflict set.

## Boundary admission

Po proven unique maximal Boundary:

- target není admitted → authoritative `INELIGIBLE` před ordinary resolution;
- target je admitted → ordinary resolution pokračuje; admission sama není ALLOW/ELIGIBLE/entitlement.

Outside SHARED/GROUP ALLOW non-admitted target neotevře. Closed Boundary nemění ordinary precedence po admission.

## Ordinary Candidate applicability

Po authoritative no-Boundary nebo successful admission vzniká material Candidate set z validních Current Binding+Revision pairs podle:

- Purpose×Selector compatibility;
- Catalog coverage;
- Binding lifecycle;
- Commercial Scope;
- subject/group applicability;
- material owner inputs.

Authoritative resolution vyžaduje `Owner-Verifiable Set Completeness Evidence` pro každý material Candidate-producing set-valued input, jehož unseen/removed member může změnit Candidate set, maximality nebo conflict.

Proto:

```text
all returned Candidates are Current
!=
complete material Candidate set is proven
```

Returned all-ALLOW set tedy není sufficient pro ELIGIBLE, pokud unseen Candidate může být narrower/incomparable/opposing DENY. Zero returned Candidates není Missing Configuration bez complete relevant Candidate-producing state.

## Material external set inputs

Podle exact decision materiality může ordinary Candidate set záviset také na complete owner sets, zejména:

- Current Commerce Customer Group Memberships;
- Catalog classification/ancestry facts pro CATEGORY matching;
- jiné material set-valued owner facts.

Partial Membership/Classification state se nesmí vydávat za complete matching context.

## Ordinary lexicographic precedence

Teprve nad complete material Candidate setem ordinary Resolution postupuje:

1. Catalog specificity;
2. Binding Commercial Scope specificity;
3. Binding subject specificity;
4. equal-rank effect conflict.

Catalog specificity:

`ALL < CATEGORY < PRODUCT < VARIANT < PACKAGE_OPTION`.

Mezi matching Categories je descendant konkrétnější než ancestor; unrelated Categories jsou incomparable.

Subject specificity:

`SHARED < COMMERCE_CUSTOMER_GROUP < SUBJECT`.

Higher-axis incomparability zastaví precedence. Several maximal same-effect Candidates podporují stejný outcome; opposing maximal ALLOW+DENY → `Assortment Configuration Conflict` → `INDETERMINATE`.

Conflict claim itself předpokládá complete relevant Candidate state; observed conflict subset není technický důvod přestat hledat material set completeness.

## Set Product outcome composition

Set component semantics je **nad** ordinary resolverem, nikoli uvnitř jeho precedence.

For one Set Product PURCHASE, the pinned Set Composition Revision supplies the complete `Assortment Purchase Constituent` identity set:

1. one top-level Set constituent; and
2. every required exact non-set component constituent.

Each constituent is resolved independently through the same full Assortment contract and same subject/context. Only their typed outcomes are composed.

Composition is conjunctive:

```text
any constituent INELIGIBLE
  -> Set PURCHASE = INELIGIBLE

no constituent INELIGIBLE,
but at least one required constituent INDETERMINATE
  -> Set PURCHASE = INDETERMINATE

all constituents ELIGIBLE
  -> Set PURCHASE = ELIGIBLE
```

A component Rule/Binding never becomes a Candidate in the Set selection's resolver. Conversely, a Set Rule never becomes a Candidate in the component resolver. There is no cross-selection DENY-overrides rule, no component specificity rank and no technical component order.

A known authoritative constituent INELIGIBLE is sufficient to prove the conjunction false; another constituent being unknown cannot turn that known business deny into ELIGIBLE. Evaluation may therefore stop after authoritative INELIGIBLE. Unevaluated siblings retain no fabricated outcome. ELIGIBLE requires authoritative success for every required constituent.

VISIBILITY remains Product-level and does not use this component composition.

## Effects and outcomes

- unique proven Boundary exclusion → `INELIGIBLE`;
- complete ordinary resolution → ALLOW → constituent `ELIGIBLE`;
- complete ordinary resolution → DENY → constituent `INELIGIBLE`;
- Set composition uses the typed constituent outcomes above;
- unproven material set completeness, Boundary conflict, Missing Configuration, broken/conflicting/unverifiable state → constituent `INDETERMINATE` or precise typed failure.

Effect sám priority nevytváří. Closed Boundary není DENY-overrides.

## Currentness before authoritative outcome

Trusted operation time není snapshot proof.

Před authoritative ELIGIBLE/INELIGIBLE evaluation podle #626/#694 final-revaliduje:

- material Fact Currentness Evidence;
- every required `Owner-Verifiable Set Completeness Evidence`.

Completeness proof může být exact decision-predicate scoped nebo safely broader podle owner contractu.

Final page, successful query, empty response, cache state, timestamp ani event silence nejsou business completeness evidence.

Changed material fact/set proof → discard affected constituent attempt + bounded retry. Retry znovu provede Boundary applicability/admission i ordinary resolution; old/new sets se nemergují a previous winner/maximal set se nedrží.

For Set PURCHASE, changed material proof in any evaluated constituent invalidates that constituent result; a composed ELIGIBLE result is publishable only when every required constituent has authoritative Current evidence.

Persistent inability to establish complete stable material inputs → `INDETERMINATE` unless another constituent already establishes authoritative `INELIGIBLE` for the conjunction.

## Evidence

Decision Evidence zachovává actual path a identities/meaning material fact + set-completeness proofs successful attemptu:

- complete Boundary no-match/unique-maximal/conflict path;
- exact immutable Boundary aggregate + admission/exclusion, pokud relevantní;
- full material ordinary participating/maximal Candidate set, pokud ordinary resolution proběhla;
- material Membership/Catalog set evidence podle relevance.

For Set PURCHASE, evidence pins the exact Set Composition Revision and complete Assortment Purchase Constituent identity set. It preserves only the constituent outcomes/evidence actually established to explain the composed result; it never fabricates outcomes for unevaluated siblings or merges constituent Candidate sets.

Valid Boundary exclusion nepotřebuje fabricate ordinary Candidate winnera.

## No technical tie-breaks

Outcome nikdy neurčuje row order, ID, lexical order, timestamps, event/import order, last-write-wins, group list order, component list order ani transport pagination.

## Children

- [ ] #670 `ASSORTMENT_ALLOW_DENY_SEMANTICS`
- [ ] #671 `ASSORTMENT_SPECIFICITY_AND_PRECEDENCE`
- [ ] #672 `ASSORTMENT_BINDING_AUDIENCE_SPECIFICITY`
- [ ] #673 `ASSORTMENT_CATALOG_TARGET_SPECIFICITY`
- [ ] #674 `ASSORTMENT_COMMERCIAL_SCOPE_SPECIFICITY`
- [ ] #675 `ASSORTMENT_MULTIPLE_CUSTOMER_GROUPS`
- [ ] #676 `ASSORTMENT_CONFLICTING_ALLOW_DENY`
- [ ] #677 `ASSORTMENT_NO_MATCHING_RULE`
- [ ] #678 `ASSORTMENT_BROKEN_EXPLICIT_CONFIGURATION`
- [ ] #679 `ASSORTMENT_DETERMINISTIC_CONFLICT_NO_TECHNICAL_ORDER`

## Acceptance

Resolver používá complete material Boundary and Candidate-producing state; positive i negative outcomes require owner-verifiable set completeness according to materiality; one/zero returned rows never prove unique/empty state by themselves; Boundary and ordinary precedence remain unchanged; one PURCHASE constituent always means one exact Catalog Selection; Set component restrictions are enforced by independent constituent decisions plus conjunctive outcome composition, not by Candidate traversal; any constituent INELIGIBLE makes the Set INELIGIBLE, all constituents must be ELIGIBLE for Set ELIGIBLE, and unresolved constituent state yields INDETERMINATE when no known deny exists; authoritative INELIGIBLE may short-circuit without fabricated sibling outcomes; changed fact/set proof retrynoutuje affected decision; technical ordering/pagination nikdy nerozhodují business outcome.