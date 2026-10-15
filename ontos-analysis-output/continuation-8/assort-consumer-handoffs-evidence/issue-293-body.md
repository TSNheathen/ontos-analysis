Parent: #261 `COMMERCE_PURCHASE_HISTORY`

# Counterparty Order History

## Purpose

Provide an authorized read-only list/detail view over customer-facing historical Orders of one exact Counterparty without copying or re-owning Order facts.

## Authorization model

The caller must satisfy both:

1. current Principal-to-Counterparty Commerce Access for the exact Counterparty; and
2. one explicit history permission scope.

Confirmed scopes:

- `OWN_ORDERS` — Orders historically submitted by the current Principal for this Counterparty;
- `ALL_COUNTERPARTY_ORDERS` — all customer-facing Orders of this Counterparty, regardless of original actor or whether they predate the caller's access.

Counterparty Buyer, Counterparty Approver, and Counterparty Access Administrator permissions do not imply `ALL_COUNTERPARTY_ORDERS` automatically.

## Rules

1. History is always scoped to one Counterparty; ACME and Beta records never mix.
2. Current access is required. Historical authorship, former employment, Party Relationship, or knowledge of an Order does not authorize current viewing.
3. `OWN_ORDERS` uses immutable historical actor attribution from Order, not current ownership or employment.
4. `ALL_COUNTERPARTY_ORDERS` may include Orders created before the Principal gained access.
5. Owning domains may mark a record or field non-customer-facing or more restricted; history permission never bypasses that rule.
6. Full current access revoke immediately removes Counterparty history access, but Orders, Counterparty attribution, and historical actor attribution remain unchanged.
7. Removing the original Buyer does not remove their Orders from views of other currently authorized Principals.
8. Current profile settings, prices, addresses, currency, Payment Terms, Purchase Limits, and permissions never rewrite historical Order content.
9. The view has no independent fixed age cutoff; retention and customer-facing visibility govern inclusion.
10. Reads preserve source/freshness and return typed degradation when owner data is unavailable.
11. Repeat Order additionally requires current purchase permission for the original Counterparty; history permission alone is insufficient.

## Acceptance

Every Principal sees exactly the permitted scope for one Counterparty, current revoke is enforced, and all historical facts remain owned and preserved by Order and related domains.