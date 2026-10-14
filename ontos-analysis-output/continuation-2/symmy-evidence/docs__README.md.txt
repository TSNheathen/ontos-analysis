BASELINE 70519ca01b2e725d796a784f6c18ddc1b93ea7ca
PATH docs/README.md

00001 # OntOS documentation
00002 
00003 This is the authority and routing map for humans and agents. Follow the shortest route that
00004 answers the task; do not load the documentation tree by default.
00005 
00006 ## Authority by question
00007 
00008 | Question                                      | Canonical owner                                                                                                      |
00009 | --------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
00010 | What is the product shape or boundary?        | [Product](PRODUCT.md)                                                                                                |
00011 | What does a domain term or invariant mean?    | The matching focused [context](../CONTEXT-MAP.md)                                                                    |
00012 | Why is a durable architecture choice accepted? | The relevant accepted [ADR](adr/README.md)                                                                           |
00013 | How must the current application implement it? | The matching current document under [`app/docs/`](../app/docs/)                                                      |
00014 | What exactly must this scoped change deliver? | The active specification explicitly named by the task or GitHub issue                                                |
00015 | What is implemented now?                       | Code, generated contracts, configuration, and tests                                                                  |
00016 
00017 These sources have different jobs rather than interchangeable rank. A context does not prescribe
00018 implementation mechanics. A specification cannot silently override accepted product semantics,
00019 an ADR, or current application guardrails. Code and tests show reality; disagreement with accepted
00020 guidance is a defect, unfinished work, or a decision that still needs to be recorded.
00021 
00022 Completed specifications and delivery evidence are historical records, not current guidance.
00023 Read them only when a task explicitly asks for provenance, regression evidence, or an earlier
00024 decision.
00025 
00026 ## Reading routes
00027 
00028 - Product scope or boundaries: [Product](PRODUCT.md), then every context row whose trigger matches.
00029 - Product language or invariants: [Context map](../CONTEXT-MAP.md), then only the matching context
00030   sections.
00031 - Architectural rationale: [ADR index](adr/README.md), then only the relevant ADR.
00032 - Application work: [`app/AGENTS.md`](../app/AGENTS.md), the
00033   [application coding guide](../app/README.md), and only the implementation documents selected by
00034   its routing table.
00035 - A scoped change: the specification explicitly named by its GitHub issue or task. Do not browse
00036   completed specifications for background.
00037 - An operational procedure for a deployed capability (rotation, fresh deployment, rollback): the
00038   matching runbook under [`docs/runbooks/`](runbooks/).
00039 
00040 Delivery dates, sequencing, open alternatives, and prioritization belong in GitHub issues.
00041 
00042 ## Canonical decision clusters
00043 
00044 | Concern                                     | Durable decision                                                                                                                                                                                      | Next focused source                                                                                                         |
00045 | ------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
00046 | MicroVertical ownership and deployment seam | [ADR-0016](adr/0016-independently-deployable-microverticals.md)                                                                                                                                       | [MicroVerticals](../app/docs/architecture/MICROVERTICALS.md)                                                                |
00047 | Module identity, contracts, and entrypoints | [ADR-0016](adr/0016-independently-deployable-microverticals.md)                                                                                                                                       | [Manifests](../app/docs/architecture/MODULE_MANIFESTS.md) and [entrypoints](../app/docs/architecture/MODULE_ENTRYPOINTS.md) |
00048 | State changes and side effects              | [ADR-0003](adr/0003-action-driven-core-evented-side-effects.md)                                                                                                                                       | [Actions](../app/docs/architecture/ACTIONS.md)                                                                              |
00049 | Authentication, authorization, and policy   | [ADR-0005](adr/0005-betterauth-spicedb-policy-layer.md), [ADR-0014](adr/0014-authenticated-principal-session.md), and [ADR-0019](adr/0019-explicit-action-authorization.md)                          | [MicroVerticals](../app/docs/architecture/MICROVERTICALS.md), [Actions](../app/docs/architecture/ACTIONS.md), and [errors](../app/docs/architecture/ERRORS.md) |
00050 | Data ownership and cross-module references  | [ADR-0004](adr/0004-postgres-canonical-neo4j-projection.md), [ADR-0006](adr/0006-explicit-domain-tables-plus-resource-ref.md), and [ADR-0010](adr/0010-separate-business-ontology-and-authz-graph.md) | [Database](../app/docs/architecture/DATABASE.md) and [governed data access](../app/docs/architecture/DATA_ACCESS.md)        |
00051 | Asynchronous delivery                       | [ADR-0009](adr/0009-postgres-outbox-idempotent-workers.md) and [ADR-0013](adr/0013-broadcast-outbox-deliveries.md)                                                                                    | [Outbox workers](../app/docs/architecture/OUTBOX_WORKERS.md)                                                                |
00052 | Shared Party identity                       | [ADR-0015](adr/0015-party-registry-owns-shared-identity.md) and [ADR-0018](adr/0018-party-registry-operational-boundaries.md)                                                                         | [Party Registry](../app/docs/architecture/PARTY_REGISTRY.md) and [OntOS context](contexts/ontos/CONTEXT.md)                |
00053 | Commerce applications                       | [ADR-0017](adr/0017-commerce-application-boundaries.md)                                                                                                                                               | [Commerce context](contexts/commerce/CONTEXT.md) and [application boundaries](../app/docs/architecture/COMMERCE_APPLICATIONS.md) |
00054 | Inventory stock identity and reservation safety | [ADR-0023](adr/0023-inventory-reservation-authority-and-commitment-fence.md), [ADR-0024](adr/0024-inventory-demand-before-stock-allocation.md), and [ADR-0026](adr/0026-single-inventory-backend-and-reservation.md)                                                               | [Inventory context](contexts/inventory/CONTEXT.md)                                                                            |
00055 | Consent and privacy semantics               | Current product decisions in the #509 planning/specification tree, constrained by accepted cross-module, authorization, evidence, and MicroVertical ADRs                                              | [Consent + Privacy context](contexts/privacy/CONTEXT.md)                                                                    |
00056 
00057 ## Supporting diagrams
00058 
00059 Diagrams explain authoritative prose but never override it:
00060 
00061 - [System context](diagrams/c4-L1-context.md)
00062 - [Runtime containers](diagrams/c4-L2-containers.md)
00063 - [MicroVertical structure](diagrams/c4-L3-microvertical.md)
00064 - [Resource references](diagrams/entity-model.md)
00065 - [Party Registry boundaries](diagrams/party-registry-boundaries.md)
00066 - [Module lifecycle](diagrams/module-lifecycle.md)
00067 - [Action flow](diagrams/runtime-action-flow.md)
00068 
00069 ## Documentation maintenance
00070 
00071 - Give each rule one canonical owner; other documents link to it instead of paraphrasing it.
00072 - Put accepted product semantics in a context, durable architectural rationale in an ADR, current
00073   implementation mechanics in `app/docs`, and open or scheduled work in GitHub.
00074 - Label accepted target architecture separately from the currently implemented contract.
00075 - Derive versions, scripts, package inventory, topology, and generated fields from their source
00076   files. Do not cache them in prose.
00077 - Keep completed specifications and delivery evidence out of default reading routes.
00078 - Keep measurements and cleanup history in the issue or pull request that produced them.
00079 - Retain superseded ADRs, normalize their status, and point to the replacement without presenting
00080   superseded details as current.
00081 - Keep only linked Mermaid sources for diagrams. Generated images and HTML are not source.
00082 - Before deleting documentation, map every unique current decision or term to its surviving owner.
