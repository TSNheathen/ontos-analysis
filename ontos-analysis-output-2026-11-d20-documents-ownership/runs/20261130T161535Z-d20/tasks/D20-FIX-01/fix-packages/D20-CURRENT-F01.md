# Pinless or reused/non-content-derived pin may miss same-size change; same healthy bytes under new pin may return CURRENT_UNVERIFIED while GET verifies.

```json
{
  "finding_id": "D20-CURRENT-F01",
  "owner": "Core Media + provider operations; runtime behavior canonical #77",
  "before": "Pinless or reused/non-content-derived pin may miss same-size change; same healthy bytes under new pin may return CURRENT_UNVERIFIED while GET verifies.",
  "after": "Keep limitations explicit; no re-pin or repair unless owner approves stronger guarantee. Obtain provider qualification scoped to pin stability.",
  "public_schema_change": false,
  "compatibility": "No public API/version change authorized; any future behavioral option requires owner approval",
  "database_writer_change": false,
  "migration_backfill": "NONE",
  "history_preservation": "All original assets and owner histories remain unchanged",
  "regression_design": "Reuse #77 pinless, stable/unstable pin, same-length changed bytes and same-bytes/new-pin assertions. Require exact expected Current vs GET and no silent pin/state/history rewrite.",
  "rollout_rollback": "No code/config/DB changes; new repair expressly not proposed for automatic implementation.",
  "status": "PROPOSED_ONLY",
  "closure_blocker": false,
  "review_disposition": "ACCEPTED"
}
```
