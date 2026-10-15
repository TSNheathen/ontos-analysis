Parent: #624
Umbrella: #620

# Assortment Specificity and Precedence

## Canonical precedence

Ordinary `Assortment Resolution` je lexikografická nad candidates `(Applicability Binding, exact Rule Revision)`:

1. Catalog specificity;
2. Binding Commercial Scope specificity;
3. Binding subject specificity;
4. equal-rank/conflict handling.

Nižší osa se použije pouze mezi candidates, které přežily předchozí osu bez incomparability.

## Closed Assortment Boundary precedes ordinary precedence

Pro exact identified subject může být applicable `Closed Assortment Boundary`. Ta není další specificity rank a nemění pořadí os níže.

- non-admitted target je před ordinary resolverem `INELIGIBLE`;
- admitted target pokračuje do ordinary resolveru;
- inclusion sama není `ALLOW`;
- outside SHARED/GROUP ALLOW non-admitted target neotevře.

Closure proto **neznamená audience-first precedence**. Bez applicable closure a po admission platí dál přesně Catalog → Commercial Scope → subject specificity.

## Catalog specificity

`ALL < CATEGORY < PRODUCT < VARIANT < PACKAGE_OPTION`.

`VARIANT` a `PACKAGE_OPTION` participují jen v `PURCHASE`; pro `VISIBILITY` končí validní specificity na `PRODUCT`.

Nested Category: descendant > ancestor. Nepříbuzné matching Categories jsou **incomparable** a nižší Commercial/Subject osa je nesmí rozseknout.

## Commercial Scope specificity

```text
        Market + Storefront
          /             \
       Market         Storefront
          \             /
           SLE + Channel
```

- combined Market+Storefront > oba single-dimension scopes;
- Market-only > baseline;
- Storefront-only > baseline;
- Market-only ⟂ Storefront-only.

Neexistuje universal `Market > Storefront` ani opačně.

## Subject specificity

Pouze při shodném/comparable winner setu z předchozích os:

`SHARED < COMMERCE_CUSTOMER_GROUP < SUBJECT`.

`SUBJECT` Binding targetuje exact Commerce Retail Customer Profile nebo Counterparty; `COMMERCE_CUSTOMER_GROUP` Binding exact Commerce Customer Group.

Broad `SUBJECT` Binding neporazí narrower Catalog candidate ani candidate s incomparable higher-axis scope. To zůstává pravda i s Closed Assortment Boundary: closed assortment se nesmí modelovat jako pokus udělat z broad SUBJECT Bindingu universal winnera.

## Effects and conflicts

`ALLOW` ani `DENY` nemá vlastní prioritu. Strictly more-specific candidate může přepsat broader effect pouze podle výše uvedeného business orderu.

Pokud po canonical precedence zůstanou maximal candidates s opposing effects, jde o `Assortment Configuration Conflict` → `INDETERMINATE`.

Several maximal candidates se stejným effectem mohou podporovat stejný outcome.

## Forbidden precedence

Winnera nikdy neurčuje row/order, Rule/Binding ID, timestamps, import/event order, last-write-wins, group list order ani universal deny/allow override.

Stejně tak closed assortment nesmí být implementován skrytou změnou precedence na `SUBJECT > Catalog`.

## Acceptance

Stejná candidate množina dává stejný ručně vysvětlitelný ordinary outcome; validní Closed Assortment Boundary může target před ordinary resolution pouze admitnout nebo vyloučit; admission nemění ordinary precedence; Catalog preceduje Commercial Scope a Commercial Scope subject specificity; higher-axis incomparability zastaví precedence; Market-only a Storefront-only jsou incomparable; technical ordering výsledek nemění.