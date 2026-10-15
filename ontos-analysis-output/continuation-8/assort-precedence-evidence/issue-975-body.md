## Summary

This draft PR builds the Assortment contract foundation for #620. It retains the policy administration and immutable commitment confirmation work, then adds owner evidence required before authoritative VISIBILITY and PURCHASE decisions can be wired.

- Fix Set PURCHASE early deny and preserve Catalog's owner-qualified selector reference; legacy rows without owner identity fail closed.
- Publish versioned Catalog selection, Set composition, and Product classification observation/currentness APIs, Commerce Customer Context membership-set and identified Retail purchasing-subject APIs, and Market/Storefront Current verifiers.
- Add Core transaction time and an immutable installed Tenant/Legal Entity scope snapshot for owner authorization and reads. Boundary Create permission targets expose the complete typed Admission Set.
- Add Assortment's tenant-fenced complete Boundary/Candidate set queries and replay verifier. PostgreSQL triggers advance the proof fence on material policy changes, including insertion into an initially empty set.
- Wire Assortment into the migrator, module contracts, Shell topology, Node federation proof, and Cloudflare worker discovery/binding. Keep the five API-only owners on Modern's API-only build path.

## Safety and remaining work

The production Assortment decision source and positive owner-authorization overlay remain unavailable/fail-closed. This PR does not claim #620 cutover. Trusted selected Channel and Guest/Counterparty purchasing-subject provenance still need approved sources; the local v1 set reader also needs an adapter into the decision resolver and final revalidation. Four historical migration candidates still lack source records or owner attestations. No cross-owner private tables or executable code are imported.

## Validation (2026-09-28)

- [Workspace gates](https://github.com/TechsioCZ/ontos/actions/runs/36460651187) passed on `adbc4fa8`: unit/component tests, static contracts, typecheck, database/migration/RLS/authorization/outbox integration including Shell E2E, Node backend federation artifact/runtime proof, Cloudflare workerd artifact/runtime proof and the full Catalog client guard, API and database boundaries, module entrypoints, code generation, tooling, deployment impact planner, and Effect rule tests.
- [Quality Audit](https://github.com/TechsioCZ/ontos/actions/runs/36460651093) passed. The lint-suppression ratchet is green; it was not relaxed.
- Local targeted checks passed for Assortment type/API contracts, Shell topology tests, Commerce Customer Context authorization fixtures, Node and Cloudflare builds, and the full Catalog client Cloudflare guard. `actionlint` reported zero errors for the changed workflow.
- Stage deployment is skipped for this PR by workflow design; it runs only after merge to `main`. The PR remains draft and has not been merged.

Refs #620
