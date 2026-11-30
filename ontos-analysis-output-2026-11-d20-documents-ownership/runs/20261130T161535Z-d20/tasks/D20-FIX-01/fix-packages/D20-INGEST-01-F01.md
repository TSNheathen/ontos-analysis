# Recovery wording should identify original asset intent, not require one immutable confirm invocation

```json
{
  "finding_id": "D20-INGEST-01-F01",
  "owner": "Core Media specification owner, with Core Action contract consultation only",
  "before": "Reserve invocation ID is durable mediaAssetId. Each uncertain confirm attempt can use a new key; same succeeded key saves reply; conditional transition arbitrates same row. Exact CI supports same-asset recovery and conflict. A no-second-seal timestamp assertion is not separately reported.",
  "after": "Specify original reserve invocation/mediaAssetId remains stable; confirm HTTP Idempotency-Key identifies an attempt; after uncertain503 use a new confirm key for the same ref under fresh capability. Do not reserve a replacement while outcome is unknown.",
  "public_schema_change": false,
  "compatibility": "No public API/version change authorized; any future behavioral option requires owner approval",
  "database_writer_change": false,
  "migration_backfill": "NONE",
  "history_preservation": "All original assets and owner histories remain unchanged",
  "regression_design": "Reuse CI-TEST-167/168/182/183/184 in canonical #34. If reviewer needs exact no-second-seal proof, request existing receipt asserting sealedAt/digest/pin unchanged on new-key ready replay, not a new local suite.",
  "rollout_rollback": "No code/schema migration proposed; documentation-only; preserve deployed behavior.",
  "status": "PROPOSED_ONLY",
  "closure_blocker": false,
  "review_disposition": "ACCEPTED"
}
```
