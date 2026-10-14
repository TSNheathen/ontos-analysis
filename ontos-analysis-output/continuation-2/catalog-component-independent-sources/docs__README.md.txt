1: # OntOS documentation
2: 
3: This is the authority and routing map for humans and agents. Follow the shortest route that
4: answers the task; do not load the documentation tree by default.
5: 
6: ## Authority by question
7: 
8: | Question                                      | Canonical owner                                                                                                      |
9: | --------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
10: | What is the product shape or boundary?        | [Product](PRODUCT.md)                                                                                                |
11: | What does a domain term or invariant mean?    | The matching focused [context](../CONTEXT-MAP.md)                                                                    |
12: | Why is a durable architecture choice accepted? | The relevant accepted [ADR](adr/README.md)                                                                           |
13: | How must the current application implement it? | The matching current document under [`app/docs/`](../app/docs/)                                                      |
14: | What exactly must this scoped change deliver? | The active specification explicitly named by the task or GitHub issue                                                |
15: | What is implemented now?                       | Code, generated contracts, configuration, and tests                                                                  |
16: 
17: These sources have different jobs rather than interchangeable rank. A context does not prescribe
18: implementation mechanics. A specification cannot silently override accepted product semantics,
19: an ADR, or current application guardrails. Code and tests show reality; disagreement with accepted
20: guidance is a defect, unfinished work, or a decision that still needs to be recorded.
21: 
22: Completed specifications and delivery evidence are historical records, not current guidance.
23: Read them only when a task explicitly asks for provenance, regression evidence, or an earlier
24: decision.
25: 
26: ## Reading routes
27: 
28: - Product scope or boundaries: [Product](PRODUCT.md), then every context row whose trigger matches.
29: - Product language or invariants: [Context map](../CONTEXT-MAP.md), then only the matching context
30:   sections.
31: - Architectural rationale: [ADR index](adr/README.md), then only the relevant ADR.
32: - Application work: [`app/AGENTS.md`](../app/AGENTS.md), the
33:   [application coding guide](../app/README.md), and only the implementation documents selected by
34:   its routing table.
35: - A scoped change: the specification explicitly named by its GitHub issue or task. Do not browse
36:   completed specifications for background.
37: - An operational procedure for a deployed capability (rotation, fresh deployment, rollback): the
38:   matching runbook under [`docs/runbooks/`](runbooks/).
39: 
40: Delivery dates, sequencing, open alternatives, and prioritization belong in GitHub issues.
41: 
42: ## Canonical decision clusters
43: 
44: | Concern                                     | Durable decision                                                                                                                                                                                      | Next focused source                                                                                                         |
45: | ------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
46: | MicroVertical ownership and deployment seam | [ADR-0016](adr/0016-independently-deployable-microverticals.md)                                                                                                                                       | [MicroVerticals](../app/docs/architecture/MICROVERTICALS.md)                                                                |
47: | Module identity, contracts, and entrypoints | [ADR-0016](adr/0016-independently-deployable-microverticals.md)                                                                                                                                       | [Manifests](../app/docs/architecture/MODULE_MANIFESTS.md) and [entrypoints](../app/docs/architecture/MODULE_ENTRYPOINTS.md) |
48: | State changes and side effects              | [ADR-0003](adr/0003-action-driven-core-evented-side-effects.md)                                                                                                                                       | [Actions](../app/docs/architecture/ACTIONS.md)                                                                              |
49: | Authentication, authorization, and policy   | [ADR-0005](adr/0005-betterauth-spicedb-policy-layer.md), [ADR-0014](adr/0014-authenticated-principal-session.md), and [ADR-0019](adr/0019-explicit-action-authorization.md)                          | [MicroVerticals](../app/docs/architecture/MICROVERTICALS.md), [Actions](../app/docs/architecture/ACTIONS.md), and [errors](../app/docs/architecture/ERRORS.md) |
50: | Data ownership and cross-module references  | [ADR-0004](adr/0004-postgres-canonical-neo4j-projection.md), [ADR-0006](adr/0006-explicit-domain-tables-plus-resource-ref.md), and [ADR-0010](adr/0010-separate-business-ontology-and-authz-graph.md) | [Database](../app/docs/architecture/DATABASE.md) and [governed data access](../app/docs/architecture/DATA_ACCESS.md)        |
51: | Asynchronous delivery                       | [ADR-0009](adr/0009-postgres-outbox-idempotent-workers.md) and [ADR-0013](adr/0013-broadcast-outbox-deliveries.md)                                                                                    | [Outbox workers](../app/docs/architecture/OUTBOX_WORKERS.md)                                                                |
52: | Shared Party identity                       | [ADR-0015](adr/0015-party-registry-owns-shared-identity.md) and [ADR-0018](adr/0018-party-registry-operational-boundaries.md)                                                                         | [Party Registry](../app/docs/architecture/PARTY_REGISTRY.md) and [OntOS context](contexts/ontos/CONTEXT.md)                |
53: | Commerce applications                       | [ADR-0017](adr/0017-commerce-application-boundaries.md)                                                                                                                                               | [Commerce context](contexts/commerce/CONTEXT.md) and [application boundaries](../app/docs/architecture/COMMERCE_APPLICATIONS.md) |
54: | Inventory stock identity and reservation safety | [ADR-0023](adr/0023-inventory-reservation-authority-and-commitment-fence.md), [ADR-0024](adr/0024-inventory-demand-before-stock-allocation.md), and [ADR-0026](adr/0026-single-inventory-backend-and-reservation.md)                                                               | [Inventory context](contexts/inventory/CONTEXT.md)                                                                            |
55: | Consent and privacy semantics               | Current product decisions in the #509 planning/specification tree, constrained by accepted cross-module, authorization, evidence, and MicroVertical ADRs                                              | [Consent + Privacy context](contexts/privacy/CONTEXT.md)                                                                    |
56: 
57: ## Supporting diagrams
58: 
59: Diagrams explain authoritative prose but never override it:
60: 
61: - [System context](diagrams/c4-L1-context.md)
62: - [Runtime containers](diagrams/c4-L2-containers.md)
63: - [MicroVertical structure](diagrams/c4-L3-microvertical.md)
64: - [Resource references](diagrams/entity-model.md)
65: - [Party Registry boundaries](diagrams/party-registry-boundaries.md)
66: - [Module lifecycle](diagrams/module-lifecycle.md)
67: - [Action flow](diagrams/runtime-action-flow.md)
68: 
69: ## Documentation maintenance
70: 
71: - Give each rule one canonical owner; other documents link to it instead of paraphrasing it.
72: - Put accepted product semantics in a context, durable architectural rationale in an ADR, current
73:   implementation mechanics in `app/docs`, and open or scheduled work in GitHub.
74: - Label accepted target architecture separately from the currently implemented contract.
75: - Derive versions, scripts, package inventory, topology, and generated fields from their source
76:   files. Do not cache them in prose.
77: - Keep completed specifications and delivery evidence out of default reading routes.
78: - Keep measurements and cleanup history in the issue or pull request that produced them.
79: - Retain superseded ADRs, normalize their status, and point to the replacement without presenting
80:   superseded details as current.
81: - Keep only linked Mermaid sources for diagrams. Generated images and HTML are not source.
82: - Before deleting documentation, map every unique current decision or term to its surviving owner.
