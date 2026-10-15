# Cross-flow: CCC Groups → Assortment → Pricing

Auditovaný main: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Výsledek: **0 nových kandidátů**, 5 bounded statických coverage rows. Whole-leaf/runtime acceptance: **false**. Produktové testy: **0**. Žádné constants změněny.

## Doložené hranice

- **Commerce Customer Group ≠ Price Group.** Membership nevytváří Pricing audience, Assignment ani Price. Platná norma [#256](https://github.com/TechsioCZ/ontos/issues/256), [#771](https://github.com/TechsioCZ/ontos/issues/771); canonické významy [Commerce context L217–250](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/contexts/commerce/CONTEXT.md#L217-L250). Nativní Pricing používá samostatný CCC Customer Price Group Resolution, nikoli Customer Group memberships.
- **CCC full-set producer zachová inclusive start/exclusive end.** [Native SQL L1088–1162](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/drizzle/20260909135000_refresh_customer_group_routines/migration.sql#L1088-L1162) čte všechny memberships exact Profile/Tenant/LE; nepaginuje. Persistence odmítá cursor. [Observe+digest](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/api/effective-customer-group-membership-set-v1.read.ts#L40-L86) a [replay](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/api/verify-effective-customer-group-membership-set-v1.read.ts#L32-L77) odlišují Current witness od row countu jako samostatné autority.
- **Assortment adapter nepromění outage v empty set.** [Adapter L82–204](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/assortment/src/adapters/commerce-customer-group-memberships.ts#L82-L204) kontroluje profile/LE/asOf/count/identity/half-open rows a replay STALE. [Resolver L654–741](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/assortment/shared/domain/ordinary-resolution.ts#L654-L741) vyžaduje completeness pro relevantní Group kandidáty, zachová všechny maximal Candidates a opposing effects konfliktují. Norma: [#667](https://github.com/TechsioCZ/ontos/issues/667), [#675](https://github.com/TechsioCZ/ontos/issues/675).
- **Proven G-price absence nemaže G Discount audience.** [Fallback L164–190](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/pricing-contracts/src/domain/price-group-fallback.ts#L164-L190) zachová ASSIGNED interpretation. [Native Discount reader L795–879/L928–961](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/src/integrations/current-pricing-decision-whole-evaluation-adapters.ts#L795-L879) z ní sestaví exact Price Group audience, ne z usedPrice Group selectoru. Norma [#761](https://github.com/TechsioCZ/ontos/issues/761), [#762](https://github.com/TechsioCZ/ontos/issues/762).

## Co nebylo uzavřeno

Assortment [production source L279–283](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/assortment/src/services/decision-evidence.repository.ts#L279-L283) je unavailable. Native buildAttempt/fact+set requests a Counterparty Profile→Counterparty Group provenance nejsou doložené; [PR975](https://github.com/TechsioCZ/ontos/pull/975) je merged, ale jeho Safety/remaining work to výslovně zachovává. Historical body zmínka draft není použitá jako současný execution status.

Pricing native Counterparty Discount reader je UNVERIFIABLE bez retained Party Revision. [CCC native PurchasingContext provider L63–79](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/services/pricing-purchase-context-owner-authority.ts#L63-L79) je záměrně unavailable. Full Catalog+Counterparty+Group composition na skutečném normálním produceru není potvrzena. Nezavádí se nový nález z future absence nebo test double. Candidate native exact-key rendezvous z `pricing-facts-lookup.json` patří primary workerovi, není zde duplikován.

Canonical ONT-AUD-0026 (předčasné NONE Price Group Assignment) a ONT-AUD-0051 (future-end membership přežije archive/reactivate) zachovány, bez nových ID. Assortment nepřenesen jako fungující consumer dopadu.

## Reprodukovatelné podklady

- `../cross-assort-group-pricing.json`: exact bounded rows, trace, source timestamps, unresolved, tests, leaf slices.
- `code-evidence.json`, `normative-evidence.json`: exact SHA/path/lines `[lo,hi]` + quotes; `code/` snapshots.
- `issue-*-fresh.json`, `issue-*-comments.json`, `pr-975-fresh.json`, `issue-*-subissues.json`: read-only raw GitHub sources.
- Fresh own body comparison #256/#667/#675/#761/#762/#770/#771/#772: no změna oproti c8start. Root PR1210/1211 a remote main dc58868c pouze temporal metadata; žádný newer code.

Primární pravidla Assortment subjects/precedence a CCC Profile/PurchaseLimit nejsou tímto balíkem nahrazena. Finding-free není clean bill ani launch acceptance.
