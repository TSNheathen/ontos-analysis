1: # Architecture decision records
2: 
3: ADRs preserve durable decisions and their rationale. Read this index, then only the decision
4: relevant to the task. An accepted ADR remains current unless a later ADR explicitly supersedes it.
5: 
6: | ADR                                                        | Decision                                                  | Status                            |
7: | ---------------------------------------------------------- | --------------------------------------------------------- | --------------------------------- |
8: | [0001](0001-microverticals-are-unified-vertical-slices.md) | MicroVerticals are unified vertical slices                | Superseded by 0016                |
9: | [0002](0002-modular-monolith-for-v0.md)                    | V0 uses a modular monolith                                | Superseded by 0016                |
10: | [0003](0003-action-driven-core-evented-side-effects.md)    | Actions own state changes; events/outbox own side effects | Accepted                          |
11: | [0004](0004-postgres-canonical-neo4j-projection.md)        | PostgreSQL is canonical; Neo4j is optional projection     | Accepted                          |
12: | [0005](0005-betterauth-spicedb-policy-layer.md)            | Separate authentication, authorization, and policy        | Accepted                          |
13: | [0006](0006-explicit-domain-tables-plus-resource-ref.md)   | Explicit domain tables plus ResourceRef                   | Accepted                          |
14: | [0007](0007-no-product-ai-in-v0.md)                        | Product AI is outside the initial product boundary        | Accepted                          |
15: | [0008](0008-module-activation-state-model.md)              | Module activation and state model                         | Partially superseded by 0016      |
16: | [0009](0009-postgres-outbox-idempotent-workers.md)         | PostgreSQL outbox and idempotent workers                  | Accepted                          |
17: | [0010](0010-separate-business-ontology-and-authz-graph.md) | Separate business and authorization graphs                | Accepted                          |
18: | [0011](0011-internal-dogfood-early.md)                     | Historical product sequencing                             | Historical planning record        |
19: | [0012](0012-pulsar-for-machine-prediction.md)              | Integrate specialist machine prediction                   | Proposed                          |
20: | [0013](0013-broadcast-outbox-deliveries.md)                | Broadcast outbox deliveries                               | Accepted                          |
21: | [0014](0014-authenticated-principal-session.md)            | Authenticated Principal Session                           | Accepted                          |
22: | [0015](0015-party-registry-owns-shared-identity.md)        | Party Registry owns shared identity                       | Accepted                          |
23: | [0016](0016-independently-deployable-microverticals.md)    | Independent MicroVertical deployment seams                | Accepted                          |
24: | [0017](0017-commerce-application-boundaries.md)            | Commerce application boundaries                           | Accepted                          |
25: | [0018](0018-party-registry-operational-boundaries.md)      | Party Registry operational boundaries                     | Accepted                          |
26: | [0019](0019-explicit-action-authorization.md)              | Explicit fail-closed Action authorization                 | Accepted                          |
27: | [0020](0020-governed-application-composition.md)           | Governed runtime Application Composition                  | Accepted                          |
28: | [0021](0021-attempt-bound-proofs-outside-order-acceptance-bundle.md) | Attempt-bound proofs stay outside the Order Acceptance Bundle | Accepted                       |
29: | [0022](0022-optional-provider-neutral-email-delivery.md)    | Optional provider-neutral email delivery capability       | Accepted                          |
30: | [0023](0023-inventory-reservation-authority-and-commitment-fence.md) | Inventory reservation authority and commitment fence | Accepted |
31: | [0024](0024-inventory-demand-before-stock-allocation.md)   | Exact Catalog Selection binds to Stock Item before allocation | Accepted                       |
32: | [0025](0025-multiple-authority-homogeneous-inventory-reservations.md) | One Attempt may use multiple authority-homogeneous Reservations | Superseded by 0026             |
33: | [0026](0026-single-inventory-backend-and-reservation.md)   | One configured Inventory Backend and one Reservation per Attempt | Accepted                       |
34: | [0027](0027-launch-order-tax-fixed-at-commitment-time.md) | Launch Order Tax is fixed at one Order Commitment Time | Accepted |
35: | [0028](0028-stage-accounts-from-operator-data.md) | Stage accounts and their rights come from operator data | Accepted |
36: | [0029](0029-tax-launch-seller-regime-and-shipping-basis.md) | TAX Launch seller regime and shipping basis | Accepted |
37: 
38: ## Status meanings
39: 
40: - **Proposed** — preserved proposal; do not implement it as an accepted rule.
41: - **Accepted** — current durable decision.
42: - **Partially superseded** — named parts remain current; the ADR body identifies what a later ADR
43:   replaced.
44: - **Superseded** — retained history; follow the named replacement without presenting
45:   superseded details as current.
46: - **Historical planning record** — preserved delivery rationale, not current architecture or
47:   sequencing guidance; current work belongs in GitHub.
48: 
49: Dates and delivery sequencing are not ADR status. Git history records when a decision changed;
50: GitHub issues own current delivery order.
