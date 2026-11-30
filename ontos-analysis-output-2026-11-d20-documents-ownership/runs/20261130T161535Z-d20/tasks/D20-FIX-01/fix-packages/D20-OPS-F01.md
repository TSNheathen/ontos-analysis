# CORE_MEDIA.md:123 says objects above partSize×10000 are accepted at reserve but end unavailable. Code grows part size from declared length, and Media always supplies that length.

```json
{
  "finding_id": "D20-OPS-F01",
  "owner": "Core Media documentation + platform operations",
  "before": "CORE_MEDIA.md:123 says objects above partSize×10000 are accepted at reserve but end unavailable. Code grows part size from declared length, and Media always supplies that length.",
  "after": "Replace only the stale two-sentence ceiling statement with dynamic formula and measured-bound qualification; no constant change.",
  "public_schema_change": false,
  "compatibility": "No public API/version change authorized; any future behavioral option requires owner approval",
  "database_writer_change": false,
  "migration_backfill": "NONE",
  "history_preservation": "All original assets and owner histories remain unchanged",
  "regression_design": "Use existing partSizeFor unit assertion and reservation-supplied size source; verify doc formula matches code. For future provider qualification request known declared size above base×10000 without writing huge real objects solely for this doc fix; do not invent test capacity. Negative checks: protocol overflow refused before reserve row; no product cap, no asset/history mutation.",
  "rollout_rollback": "Doc-only owner-reviewed patch; revert wording if contract changes. No DB migration/config/grant/rollout.",
  "status": "PROPOSED_ONLY",
  "closure_blocker": false,
  "review_disposition": "ACCEPTED"
}
```
