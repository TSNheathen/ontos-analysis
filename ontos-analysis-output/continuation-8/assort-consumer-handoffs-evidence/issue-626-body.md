Parent: #620

# Assortment Resolution Evidence and Currentness

**Aktuální sjednocená specifikace.** Authoritative Assortment decision musí být vysvětlitelný, přesně bound na inputs a Current pouze tehdy, když jsou final-revalidated jak material individual facts, tak všechny material set-valued inputs, jejichž úplnost může změnit exact decision.

## Canonical Currentness distinction

Canonical contract explicitně odděluje dva druhy owner-verifiable evidence:

### Fact Currentness Evidence

Dokazuje, že jeden exact material fact použitý evaluation je stále Current.

### `Owner-Verifiable Set Completeness Evidence`

Dokazuje, že pro jeden exact decision-relevant predicate/scope představuje observed set **úplnou množinu všech Current facts**, jejichž přítomnost nebo nepřítomnost může změnit decision.

Platí:

```text
all returned facts are Current
!=
all material facts were returned
```

Revalidace jednotlivých resources nikdy sama neprokazuje completeness množiny.

## Decision evidence

Evidence zachovává minimálně:

- Decision Purpose;
- Product pro `VISIBILITY` nebo exact Catalog Selection pro `PURCHASE`;
- trusted Tenant / Selling Legal Entity / Channel / Commerce Market / Storefront context;
- Guest Purchase Context nebo exact Purchasing Subject;
- relevantní Profile/Counterparty a Commerce Customer Group Membership evidence;
- Closed Assortment Boundary path pro identified subject;
- exact participating Applicability Bindings + lifecycle evidence pro ordinary resolution;
- exact immutable Rule Revisions;
- Catalog/classification evidence material pro Boundary admission/ordinary matching;
- full participating/maximal ordinary Candidate set, pokud ordinary resolution proběhla;
- trusted operation time;
- material Fact Currentness Evidence;
- material Owner-Verifiable Set Completeness Evidence;
- případnou Assortment Commitment Confirmation jako samostatný attempt-bound proof podle #699/#707, nikoli jako část ordinary Currentness proofu.

## Material set-valued inputs

Set Completeness Evidence je required pro každý owner input, kde další nebo chybějící Current member může změnit applicability, maximality, specificity, conflict, admission, Candidate set nebo final outcome.

Podle relevance to zahrnuje minimálně:

- applicable `Closed Assortment Boundary` set;
- Current `Commerce Customer Group Membership` set;
- ordinary Binding / Candidate-producing applicability set;
- material Catalog classification / ancestry set;
- jakýkoli další set-valued owner input se stejnou decision materiality.

Confirmed non-material set dependency exact decision neblokuje.

## Predicate scope

Canonical minimum není snapshot celé owner databáze.

Set Completeness Evidence může být:

- exact decision-predicate scoped; nebo
- prokazatelně broader owner scope, pokud owner contract garantuje, že každá změna factu schopného změnit exact predicate proof zneplatní.

Například Boundary completeness může být scoped na exact subject + Purpose + SLE + Channel + relevantní Market/Storefront + operation time.

Unrelated change mimo bezpečně proven predicate nemusí decision invalidovat. Owner smí použít hrubší collection revision, ale širší invalidation je implementation property, nikoli canonical business requirement.

## Negative set claims

Authoritative tvrzení typu:

- no Closed Assortment Boundary;
- no relevant Membership;
- no matching Binding/Candidate;
- no relevant classification;
- Assortment Missing Configuration;

vyžaduje complete relevant set proof.

Zero returned rows, empty payload, last page, `has_more=false`, cache miss ani successful query execution nejsou samy business completeness evidence.

## Positive set claims

Completeness je stejně mandatory pro positive conclusions, pokud unseen member může změnit výsledek.

Příklady:

- one returned Boundary není důkaz `unique maximal Boundary`;
- returned maximal ALLOW Candidates nejsou authoritative `ELIGIBLE`, pokud unseen Candidate může být narrower, incomparable nebo opposing DENY;
- one known Group Membership není důkaz, že subject nemá jiný relevantní Membership.

## Closed Assortment Boundary evidence

Complete Admission Set uvnitř jednoho Boundary je immutable aggregate meaning a není row-set completeness problem.

Canonical currentness contract dokazuje completeness **množiny applicable Boundary aggregates**.

Decision Evidence proto musí prokázat jeden z pravdivých paths:

- authoritative no-Boundary;
- one unique maximal Boundary;
- complete maximal Boundary conflict set.

Validní Boundary exclusion nepotřebuje fabricate ordinary Candidate winnera.

## Currentness and final revalidation

Jedno trusted operation time není distributed snapshot proof.

Před authoritative `ELIGIBLE` nebo `INELIGIBLE` evaluation final-revaliduje:

1. všechny material Fact Currentness Evidence;
2. všechny material Owner-Verifiable Set Completeness Evidence.

Outcome:

- všechny relevantní proofs stále validní → decision může být Current;
- material fact nebo set proof se změnil → celý evaluation attempt se zahodí a bounded retrynoutuje;
- required state se v bounded retry policy nestabilizuje / completeness nelze ověřit → `INDETERMINATE` nebo přesnější typed currentness/dependency failure.

Retry znovu provede affected business resolution; nesmí spojovat old set members s new state ani zachovat winnera/maximal set z předchozího attemptu.

## Unknown completeness is not absence

Unverifiable completeness není:

- empty Membership set;
- no matching Binding;
- no Closed Assortment Boundary;
- unique maximal Boundary;
- Missing Configuration;
- Boundary admission/exclusion;
- ALLOW;
- DENY;
- `INELIGIBLE for safety`.

## Staleness

`stale` je evidence state, ne čtvrtý top-level outcome.

Stored evidence přestává být Current také tehdy, když se změní material set completeness/maximality, i když všechny dříve observed individual resources zůstaly beze změny.

Ordinary prospective staleness po source change je oddělená od validity již vydané attempt-bound Confirmation.

## Assortment Commitment Confirmation

Confirmation lze vydat pouze z Current `PURCHASE=ELIGIBLE`, které prošlo complete currentness and set-completeness contractem:

- complete material Boundary applicability/no-Boundary proof;
- complete material Membership/Candidate-producing/Catalog set proofs podle relevance;
- ordinary ALLOW resolution;
- final fact + set-completeness revalidation.

Jedna Confirmation kryje one exact caller-selected/Assortment-validated ordinary `Assortment Candidate` + exact Order Commitment Attempt + exact #330 Bundle/purchase meaning. Set Completeness Evidence a Boundary admission jsou source Decision Evidence, ne covered Candidate.

Podle #699 je Confirmation bounded owner guarantee s canonical validity `[issued_at, expires_at)` a maximem 30 sekund.

Ordinary Assortment source changes po issuance — včetně Boundary/Binding/Membership/Catalog/Candidate-set changes — invalidují prospective Current Decision Evidence pro nové evaluace, ale **nerevokují** již vydanou unexpired exact-bound Confirmation.

Covered Candidate musí být Current/maximal ALLOW při issuance; nemusí zůstat Current po celé validity window.

Binding mismatch není revocation. Jiný Attempt/Bundle/Candidate/selection/context je mimo scope proofu.

Expiry se neprodlužuje in-place. Renewal je nové issuance z nové Current `PURCHASE=ELIGIBLE` evaluace, která prošla complete fact-currentness and set-completeness contractem, znovu obsahuje requested Candidate jako maximal ALLOW a zůstává kompatibilní se stejným exact Attempt + #330 Bundle. Bundle-changing evidence používá #331 replacement path.

Events Confirmation nerevokují. Zero-stale hard stop zůstává jiný mandatory commitment gate.

## Historical truth

Historical/Accepted evidence zachovává evidence successful validated attemptu. Later Boundary, Membership, Binding, Catalog classification nebo jiný set member nepřepisuje minulý outcome.

Likewise later source changes, expiry nebo renewal nepřepisují Confirmation proof instance, který už byl použit committed Orderem.

## Children

- [ ] #690 `ASSORTMENT_EVIDENCE_EXACT_CATALOG_SELECTION_REVISIONS`
- [ ] #691 `ASSORTMENT_EVIDENCE_TRUSTED_PURCHASING_CONTEXT`
- [ ] #692 `ASSORTMENT_EVIDENCE_EFFECTIVE_SUBJECT_AND_GROUPS`
- [ ] #693 `ASSORTMENT_EVIDENCE_BINDINGS_AND_RULE_REVISIONS`
- [ ] #694 `ASSORTMENT_EVIDENCE_TRUSTED_OPERATION_TIME`
- [ ] #695 `ASSORTMENT_EVIDENCE_VALIDITY_AND_EXPIRY`
- [ ] #696 `ASSORTMENT_STALE_RESULT_SEMANTICS`
- [ ] #697 `ASSORTMENT_DEPENDENCY_OUTAGE_IS_INDETERMINATE`
- [ ] #698 `ASSORTMENT_CONTEXT_OR_SELECTION_CHANGE_INVALIDATES_RESULT`
- [ ] #699 `ASSORTMENT_OWNER_VERIFIABLE_VALIDITY_THROUGH_ORDER_COMMITMENT`

## Acceptance

Fact Currentness a Set Completeness jsou oddělené proofs; každý material set-valued input má owner-verifiable completeness; completeness chrání positive i negative claims; proof smí být exact-predicate scoped nebo bezpečně broader; transport pagination není business completeness; insert/removal/material matching change invaliduje relevantní set proof; final publication revaliduje facts i sets; changed proof vede na full bounded retry; persistent uncertainty je INDETERMINATE; Missing Configuration/no-Boundary/ELIGIBLE/INELIGIBLE nikdy nevzniknou z incomplete material setu; Confirmation je bounded non-revocable guarantee přes ordinary source changes do expiry a renewal je nové issuance z complete Current positive evaluation.