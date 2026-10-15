Parent: #624
Umbrella: #620

# Assortment ALLOW / DENY Semantics

## Canonical effects

Launch `Assortment Effect` má právě dvě hodnoty:

- `ALLOW`;
- `DENY`.

Effect je business meaning jedné immutable `Assortment Rule Revision`, nikoliv top-level decision outcome. Runtime ordinary `Assortment Resolution` pracuje nad applicable candidates `(Applicability Binding, exact Rule Revision)` a odvodí `ELIGIBLE`, `INELIGIBLE` nebo `INDETERMINATE`.

## No implicit priority

`ALLOW` ani `DENY` nemá inherentní prioritu. Strictly more-specific candidate může přepsat broader ALLOW i broader DENY pouze podle canonical lexicographic/partial-order specificity.

Pokud maximal candidates s opposing effects nelze businessově seřadit — včetně higher-axis incomparability — jde o `Assortment Configuration Conflict` → `INDETERMINATE`. Launch nemá universal deny-overrides ani allow-overrides heuristiku.

## Closed Assortment Boundary is not Effect priority

`Closed Assortment Boundary` pro exact identified subject je restriktivní admission contract vyhodnocený **před** ordinary Rule/Binding Effect resolution.

- target mimo validní applicable boundary → `INELIGIBLE` jako explicitní business exclusion;
- target uvnitř boundary → pokračuje ordinary Assortment Resolution;
- inclusion sama není `ALLOW` ani entitlement;
- outside `SHARED`/`COMMERCE_CUSTOMER_GROUP` ALLOW nemůže non-admitted target reopenout;
- admitted target stále může ordinary resolver zablokovat `DENY` nebo skončit `INDETERMINATE`.

Closure tedy **neznamená `DENY > ALLOW`** a ordinary `SUBJECT + ALL = DENY` samo o sobě closed assortment nevytváří.

## Missing configuration

Absence applicable candidate/baseline v podporovaném flow je `Assortment Missing Configuration`, ne implicitní ALLOW nebo DENY.

Broken explicit Applicability Binding nebo pinned Rule Revision není absence a nesmí silent fallbackem broadeningem vytvořit ALLOW.

Validní applicable Closed Assortment Boundary s non-admitted targetem naopak není missing configuration; je to známý business exclusion → `INELIGIBLE`.

## Purpose separation

Effect i Closed Assortment Boundary jsou purpose-specific. ALLOW/DENY nebo closure z VISIBILITY nejsou PURCHASE authority a naopak.

## Boundaries

ALLOW není Principal Permission a DENY není Catalog retirement/Availability/Price result. Binding applicability ani jiný gate Effect nemění význam Rule Revision Effectu. Closed Assortment Boundary není ordinary Rule Effect.

## Acceptance

Effects jsou pouze ALLOW/DENY, bez implicitní priority; ordinary outcome vzniká resolution nad Binding+Revision candidates; explicitní Closed Assortment Boundary může před ordinary resolution vyloučit non-admitted subject target jako INELIGIBLE bez zavedení DENY-overrides; admitted target dál používá ordinary resolver; missing configuration není default effect; opposing maximal/effect-incomparable state je conflict/INDETERMINATE; purpose boundaries se nemíchají.

## Reference

#620/#624/#676/#677, Assortment CONTEXT.