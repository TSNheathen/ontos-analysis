# Proposed changes — e204e62807a2485f962dc83b3a79d1ef7b24a288

- **D20-INGEST-01-F01 / LOW SPEC_DRIFT:** Replace ambiguous “same Core Action” recovery wording with stable original reserve invocation/mediaAssetId plus per-attempt confirm key and fresh authorization. Preserve current behavior; no new store/orchestrator. Exact files, before/after and regression reuse are in remediation-design.md.
- **D20-INGEST-01-F02 / MEDIUM EVIDENCE_GAP:** Keep CORE_MEDIA session decisions REPORTED_APPROVED and request authoritative confirmation only if needed to resolve a real conflict. Do not invent an implementation defect or revert reported approved behavior.
- **Q06 NO_NEW_REQUIREMENT:** No idempotency TTL/cleanup found; no indefinite replay/retention guarantee. Client retains original reserve key/payload/ref. Any future expiry policy must define recovery; no new TTL constant proposed.

CI-FROZEN supports named original-asset recovery/conflict/revoke/concurrency assertions. Canonical #34 audit review remains external, but its absence is not itself a product closure blocker. No new runtime trace or execution, code change, DB migration, product limit, scanner, cleanup or demo gate. All constants unchanged.
