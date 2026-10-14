# Nezávislé ověření PRCALC-01

**Výsledek: potvrzeno staticky, high / high confidence v přesném scope.**

Provider `read_current_commercial_fee_set_v1` zachovává skutečný statement observation.
Consumer však vyžaduje `feeSet.observedAt == decision.operationTime`. Při otherwise valid
CURRENT payload a nenulovém rozdílu canonical milisekund vrací `STALE_CURRENT_SET`, i pro
proven empty Fee set. Whole evaluator to mapuje na **PRICING_INDETERMINATE /
CURRENTNESS_UNVERIFIABLE**. Customer projection je typed retryable PRICING_INDETERMINATE,
bez interního reasonCode. Bounded retry nemění původní request operationTime.

Nejde o každý Pricing request: NO_APPLICABLE_PRICE je před Fee stage, same-millisecond
observation může být shodná, a předchozí stages musí být validní. Není tvrzena deployed
incidence ani proveden runtime test. Mise a node_modules chybí; žádné instalace/workaround.

V 63 Pricing migracích a globálním exact-reference search 8880 TS/MTS/SQL souborů nebyl
nalezen pozdější SQL wrapper/reset či consumer input rewriting. #773/#786/#787/#790 body
+ všechny comments zachovávají zákaz false-stale jen kvůli latenci. PR #1072 merged před
baseline prohlašuje completion, ale specifický equality guard zůstává. ONT-AUD-0004 je jiný
(dokumentační commitment glossary handoff), zde actual ordinary Fee execution chain.

13 požadovaných skupin polí, precise file/symbol/line evidence a limits jsou v JSON.
Exact code/source text, URL a metadata jsou v `fee-time-sources/`.
Baseline zůstává 70519ca01b2e725d796a784f6c18ddc1b93ea7ca. Constants/product files nezměněny.
