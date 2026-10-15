## What changed

- adds ADR-0018 with explicit Legal Entity/Party ownership, tenant-vs-Legal-Entity authorization, atomic Party Create, durable Party Match Decisions, common assertion semantics, merge safety, Core Search, and migration boundaries
- adds the implementation contract for `party.registry`, including Resource/Action scopes, canonical invariants, exact matching, committed ambiguity cases, indeterminate-commit recovery, correction, Counterparty lifecycle, merge readiness, Contacts replacement, and focused behavioral tests
- expands `CONTEXT.md` with the missing Party Registry ubiquitous language and fixes Organization Registry, Legal Entity, Core Search, provider, and source-reference terminology
- refines ADR-0015 so managed Legal Entities are not mirrored as Parties and repository Contacts replacement is separated from migration of a verified live External Business System
- rewrites the ARES reference so it owns provider lookup/resilience only; all canonical application goes through Party Registry Actions
- registers Party Registry in the application coding guide, adds a boundary diagram, and updates documentation indexes

## Key delivery decisions

- Party and Legal Entity remain distinct typed Resources
- strong identifier claims are enforced in the canonical Party Registry transaction; search never owns uniqueness
- `CREATED`, `MATCHED_EXISTING`, and `AMBIGUOUS` are committed results backed by a durable Party Match Decision
- Party identity operations target Tenant authority; Counterparty operations target Legal Entity/Counterparty authority
- V1 roles are CUSTOMER and SUPPLIER; generic BUSINESS_PARTNER, BRANCH_OF, OTHER, fuzzy auto-match, and production merge execution stay out until their real behavioral contracts exist
- the current repository Contacts implementation is replaced directly; no repository-only dual-write or compatibility layer

## Validation

Compared `main...docs/party-registry-foundations`: 9 changed files, branch is 14 commits ahead and 0 behind. All current review findings were fixed and their threads resolved. The ARES provider contract was checked against the official public OpenAPI/Swagger surface on 2026-09-01.

Changes are documentation-only. Runtime capability is not claimed; `PARTY_REGISTRY.md` defines the focused concurrency, authorization, recovery, lifecycle, RLS, event/outbox, and replacement behaviors implementation must prove.

Relates #179.
