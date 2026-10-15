Parent: #624
Umbrella: #620

# Conflicting ALLOW / DENY at Maximal Assortment Rank

## Canonical rule

Ordinary resolver pracuje s candidates `(Applicability Binding, exact Rule Revision)` a lexikografickou/partial-order precedence.

Pokud po canonical ordinary resolution zůstanou **maximal candidates** s opposing `ALLOW` a `DENY`, které nelze dále businessově seřadit, jde o `Assortment Configuration Conflict` a top-level outcome je `INDETERMINATE`.

To zahrnuje nejen exact same rank, ale také higher-axis **incomparable** maximal candidates, například Market-only vs Storefront-only nebo nepříbuzné Categories při jinak relevantním matchi.

## Closed Assortment Boundary is not a conflict participant

`Closed Assortment Boundary` není ordinary ALLOW/DENY candidate a nevstupuje do maximal-effect conflict setu.

- non-admitted target skončí `INELIGIBLE` před ordinary conflict resolution;
- admitted target pokračuje do ordinary candidate resolution a může následně skončit `ELIGIBLE`, `INELIGIBLE` nebo `INDETERMINATE` podle běžných pravidel.

Proto kombinace „Closed Boundary excludes Product B“ + „SHARED PRODUCT B = ALLOW“ není `Assortment Configuration Conflict`; boundary explicitně nepřipustila target do ordinary resolution. Stejně tak inclusion sama není opposing ALLOW proti ordinary DENY.

## No implicit winner

Launch nepoužívá universal DENY-overrides, ALLOW-overrides, timestamps, Rule/Binding IDs, database/import/event order, last-write-wins ani „přísnější pro jistotu“.

Closed assortment tento zákaz nemění: je admission boundary, nikoli skrytý winner mezi ordinary effects.

## Same-effect maximal candidates

Several maximal candidates se stejným effectem nejsou ALLOW/DENY conflict. Mohou podporovat stejný outcome; evidence však musí zachovat relevantní candidate set a administration může redundantní konfiguraci exponovat.

## Consumer behavior

Protected consumer nesmí ordinary conflict prezentovat jako `ELIGIBLE` ani jako authoritative business `INELIGIBLE`. Safe reason je configuration conflict / inability to decide.

Validní Closed Assortment Boundary exclusion je naopak known business `INELIGIBLE`, nikoli conflict.

## Acceptance

Opposing maximal ordinary candidates bez canonical specificity winnera vždy vedou na explicitní conflict/INDETERMINATE; validní Closed Assortment Boundary exclusion není ordinary conflict a vede na INELIGIBLE před resolverem; admitted target stále může ordinary conflict vyprodukovat; higher-axis incomparability se lower-axis heuristicou nerozbíjí a technický údaj winnera nikdy neurčuje.