# Reported session approvals need durable provenance, not automatic rollback

```json
{
  "finding_id": "D20-AUTHORITY-F01",
  "owner": "D20 requirement/PO records owner",
  "before": "Implementation summary reports approval; underlying session records not supplied. D22 amendments independently pinned and verified.",
  "after": "Attach existing immutable decision record if available and state exact superseded clause. Do not change behavior or reopen historical scope merely due older GOLD wording.",
  "public_schema_change": false,
  "compatibility": "No public API/version change authorized; any future behavioral option requires owner approval",
  "database_writer_change": false,
  "migration_backfill": "NONE",
  "history_preservation": "All original assets and owner histories remain unchanged",
  "regression_design": "Review amended wording against unchanged byte boundary, same asset/fresh confirm key and Catalog declaredCall; no new execution.",
  "rollout_rollback": "Documentation-only; no DB, permission or runtime changes.",
  "status": "PROPOSED_ONLY",
  "closure_blocker": false,
  "review_disposition": "ACCEPTED"
}
```
