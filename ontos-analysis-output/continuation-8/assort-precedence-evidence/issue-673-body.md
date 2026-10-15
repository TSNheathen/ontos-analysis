Parent: #624
Umbrella: #620

# Assortment Catalog Specificity

## Canonical specificity

Applicable ordinary `Assortment Candidates` se na Catalog axis porovnávají podle selectoru jejich exact Rule Revision:

`ALL < CATEGORY < PRODUCT < VARIANT < PACKAGE_OPTION`.

`VARIANT` a `PACKAGE_OPTION` participují pouze v `PURCHASE`; pro `VISIBILITY` končí supported specificity na `PRODUCT`.

## CATEGORY partial order

`CATEGORY` znamená Current Product Category subtree.

- descendant matching Category > ancestor matching Category;
- unrelated matching Categories jsou incomparable.

Pokud highest Catalog Candidates jsou incomparable, Commercial Scope ani subject specificity tuto situaci nesmí rozseknout. Opposing effects mohou skončit `Assortment Configuration Conflict` → `INDETERMINATE`; same-effect Candidates mohou podporovat stejný outcome.

## Classification completeness

Category specificity/matching je authoritative pouze tehdy, když material Product classification/ancestry input je owner-verifiably complete podle #626/#690/#694.

Platí:

```text
all observed Category facts are Current
!=
complete material Category matching state
```

Unseen Product classification nebo ancestry fact může:

- přidat další matching CATEGORY Candidate;
- vytvořit narrower descendant Candidate;
- vytvořit higher-axis incomparability;
- změnit Boundary Admission Set coverage.

Proto observed Category match ani no-match není authoritative, pokud relevantní classification/ancestry set completeness není proven.

## Product hierarchy

- PRODUCT > CATEGORY/ALL;
- VARIANT > PRODUCT;
- PACKAGE_OPTION > VARIANT.

Broad SUBJECT Binding na ALL nepřeskočí narrower Product/Variant/Package Candidate, protože Catalog specificity je první ordinary resolver osa.

## Effect neutrality

Specificity není DENY-overrides. Effect prioritu nevytváří.

## Evidence/currentness

Exact Product/Variant/Package facts používají Fact Currentness Evidence. Material CATEGORY classification/ancestry set používá `Owner-Verifiable Set Completeness Evidence`.

Oba proof types se final-revalidují. Changed proof discardne whole attempt + bounded retry; persistent incomplete Catalog state → INDETERMINATE.

Final query page, current returned classification rows, cache nebo event silence nejsou business completeness proof.

## Acceptance

Catalog specificity se vyhodnocuje nad complete material matching state; nested Category precedence je descendant>ancestor; unrelated Categories jsou incomparable; incomplete classification/ancestry state nikdy nevytváří authoritative match/no-match/winner/conflict; fact+set proofs jsou final-revalidated a technical ordering nic nerozhoduje.