Parent: #748
Umbrella: #738

# Pricing Cart Checkout Order Boundary

## Execution scope — NOW

Pro #253 krok 10 dodává Pricing **vlastní public read/revalidation, typed outcomes, safe payload a contract pro rozpoznání změněných navržených cen**, včetně owner testů. Pricing nevlastní Cart/Checkout/Approval/Order workflow.

Skutečné adopce jsou oddělené: **PARK #898 Cart (krok 29), #900 Limits/Approval (32), #901 Checkout (33), #899 Accepted Order model (31) a #902 Order Commitment Gate (34)**. Zákaznická edge/application integrace je #895/#896. Stav každého issue se ověřuje podle labels, nikoli podle existence tohoto kontraktu nebo GOLD.

## Owners a exact purchase

Cart vlastní mutable prospective purchase, Checkout koordinaci Current owner validation a voleb, Order durable Accepted history. Pricing vlastní whole-candidate Current Decision/Result, explicitní Quotation a Pricing Commitment Confirmation. Původní stable Purchase Demand Occurrences s exact Catalog Selection, konkrétní Variant, material Package/configuration/Set meaning a Quantity+Unit se neslučují ani nerozdělují. Simple Product má single explicit Variant; Product-only Price neexistuje.

Před Pricingem musí být trusted SLE+Channel+Commerce Market, skutečný subject-or-Guest, resolved currency a required owner evidence. Missing Variant/Market nebo neověřená client ID nejsou důvodem odhadnout levnější context či dostupnou cenu.

## Existing Currency Support integration zůstává NOW

#759/#753/#786 zachovávají a opravují existující support module/Action/read/Commerce adapter na jednu Tenant Currency Support capability, Launch `{CZK}`. Cart/Subject/SLE/Channel/Market/Storefront/contextRevision nejsou support key. Support read nepotřebuje Cart/Variant/již resolved currency; Purchase Currency Resolution má vlastní choice/preference/policy.

Versioned client/adapter musí zachovat required Currentness/Set Completeness, root/revision, observation/effectivity a validity evidence nebo skutečně owner-verifiable reference. `{pricingRevision,supportedCurrencies}` sama nestačí. Běžná latence není STALE a timestamps se nefalšují. Již existující koordinované upstream integration surfaces se neopomíjejí; closed owner issues se nemění a existence adaptéru není důkaz funkční preference cesty.

## Current Result versus stale display

Backend používá exact Price lookup #763/#764, bounded Group/no-group cestu #761/#762 a complete whole-candidate calculation. Jedna nalezená Price není PRICE_RESOLVED; Group base Price a independent contractual layers se mohou skládat bez nového automatického Level modelu.

Retained Cart/cache amount může být pouze explicitně informativní display-only state podle consumer contractu. Cache, TTL, payload hash a event silence nejsou Current authority. Pricing dodá truthful Current/known invalid/conflict/absence/stale/indeterminate outcomes; ne nulu, partial success nebo jinou currency/selection jako fallback.

Material fact/set evidence se final-revaliduje s bounded fresh retry bez old/new mixu. Cart/Checkout později nesmějí retained výsledek přeznačit na nově ověřené terms nebo indefinite guarantee.

## Price Reconfirmation — oba směry

**Změna navržené ceny nahoru i dolů vyžaduje explicitní customer/Buyer reconfirmation před pokračováním pod změněnými terms.** Levnější cena není automaticky stejný odsouhlasený purchase.

NOW Pricing poskytne nové authoritative terms, jejich přesný binding/evidence a jednoznačný changed-price/reconfirmation-required contract. Skutečné zobrazení a získání potvrzení v Cart/Approval/Checkout provádějí #898/#900/#901 při jejich aktivaci; nesmějí změnit toto již schválené pravidlo.

Material změna candidate, Quantity, occurrence partition, seller/Channel/Market, subject/Group nebo terms/evidence se nesmí schovat stejným totalem. Approved proposal a Accepted Order nejsou mutable Pricing outputs.

Validní exact-matching Quotation zachovává quoted terms, i když ordinary Current Price změnila hodnotu. Pouhý pohyb ordinary ceny není změna garantovaných terms a nevyvolává jejich tiché přecenění.

## Guest a guarantees

Guest Quote zůstává exact Guest Purchase Context/session/evidence a candidate/context-bound, není fake Subject/Profile ani bearer authority. Guest→authenticated/profile-backed transition vyžaduje fresh Pricing a podle potřeby novou Quotation; původní se nepřenáší ani nerebinduje.

Quotation je immutable pre-Tax guarantee na vlastním half-open intervalu bez ordinary early revocation pro matching candidate. Tax-only change ji sama neinvaliduje; ostatní owner gates zůstávají nezávislé.

#788 NOW dodává Current-backed i Quotation-backed Confirmation issuance/verification/renewal. Quote-backed cesta nově ověří platnou exact Quote nad jejími původními terms bez ordinary repricingu. Nová Confirmation je samostatná immutable instance, nejvýše30s, u quote-backed nejdéle do quote.valid_until. Source outage a unverifiable guarantee jsou odlišné outcomes.

## Commitment a Accepted handoff — zachovaný contract

#330 Bundle nese immutable prospective purchase a Pricing terms/Decision evidence. #329 Attempt je bound na jeden unchanged Bundle. Confirmation patří do #329 Proof Set **mimo Bundle hash a mutable Pricing Result**. Changed Bundle-contained evidence znamená jiný Bundle i při unchanged economics; starý Attempt se nerebinduje.

Renewal není in-place prodloužení, nový Attempt/Bundle nebo způsob propašovat jiný nákup. Actual orchestrace a nezávislé Payment/Approval/Inventory/Tax gates jsou PARK #902, ne implementace tohoto boundary issue.

#789 NOW předává actual published amounts, currency, used source/precision/floor/allocation a konkrétní Quote-to-Confirmation lineage. Jejich actual Order adoption je #899. Fees se nepřičítají podruhé, Delivery/Tax jsou oddělené. Pozdější Current změna, migration, profile, expiry nebo reissue Accepted history nepřepočítají; Repeat Order je nový prospective purchase.

## Backend safety a odložené surfaces

Storefront nikdy není monetary selector nebo financial owner. Pricing safe projection jednoho Resultu, permissions, allowlist, sanitizace nested/error/export a truthful typed responses jsou NOW #790/#791/#799/#800, nikoli budoucí UI filtr. Required internal proofs se nesmějí ztratit kvůli public sanitizaci.

Actual customer application a downstream final-payable composition mají vlastní aktivované ownery. Browser nepočítá Price, Tax, FX nebo balancing pennies. Origin může být audit/security metadata, ne price key; Guest/session/Permission a exact bindings zůstávají povinné.

## Migration a currency boundary

Current Pricing zachová **generalized currency-aware contracts, existující EUR-aware support/adapter paths a explicitní currency v monetary identities**, současně implementuje Launch-enabled `{CZK}` a controlled owner-local migration/recovery tests. **LATER #891 je activation gate další měny, nikoli odklad generalized engine.** Native měna není implicitní FX a chybějící Price neopravňuje změnit purchase currency.

Skutečná integrovaná rehearsal/production acceptance/live cutover jsou PARK #903–#905; žádná dvojí writable authority nebo přeznačení legacy evidence se nepovoluje. Popsané budoucí acceptance podmínky nejsou NOW pokyn k provozním změnám.

## Done when — Pricing owner boundary

Actual Pricing tests a #890 prokážou whole-candidate inputs/calculation, truthful stale versus Current/guaranteed outcomes, reconfirmation-required výstup při růstu i poklesu, Guest transition a quote validity, exact proof/Bundle separation, safe output a lossless existing Currency Support evidence/time behavior.

Contract fixtures pro Cart/Checkout/Order jsou výslovně odlišeny od reálného consumer end-to-end průchodu. Ten ověří až #898/#899/#900/#901/#902 po aktivaci; **není podmínkou uzavření tohoto NOW issue**. Support-array mock není důkaz engine ani dokončeného downstream workflow.

## Reference

#738/#748/#752/#753/#754/#759/#761/#762/#763/#764/#772/#782–#789/#790/#791/#792/#793/#799/#800/#807/#809/#890–#902/#903–#905; #263/#282/#318/#323/#329/#330/#333/#344 jsou samostatní owners.