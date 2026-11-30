# Bounded remediation — e204e62807a2485f962dc83b3a79d1ef7b24a288

## Original intent versus confirmation attempt

Affected authority: #1434 BR-10/11/13; `ingest.ts::confirmAssetRequest`, `confirm-upload.ts::confirmReservedUpload`, `confirm-asset.action.ts::handleConfirmAsset`, existing Core Action idempotency contract. Before wording “original Core Action” can imply every retry uses the same confirm invocation. Proposed wording: **Preserve original reserve invocation/mediaAssetId and content declaration. Each confirmation attempt may have a new Idempotency-Key after uncertain503, with fresh caller capability. A succeeded same-key retry replays the committed effect. A new key still confirms the same row; ready/failed is not re-sealed.** Do not replace an unresolved intent with a new reserve.

No product code, alternate orchestrator, table, migration or retry policy is proposed. Exact CI-TEST-167/168/182/183/184 is inherited, not rerun. The selected CI asserts one asset and final bytes but not a separate sealedAt-write count; if required, canonical #34 should supply that precise receipt. Post-restart and expiry behavior are not silently inferred from same-process CI. No D20 expiry mechanism was found; indefinite retention/replay is not promised.

## Reported decisions

CORE_MEDIA.md155–166 is REPORTED_APPROVED only. Keep reservation uploaded response, required declarations and accepted unsealed byte-hop risk unchanged. Reconcile authority in the ledger, not by reverting to older GOLD. #1443 D22 delta does not activate #1668, remove upload requirements or permit impersonation.

## Rollout / rollback / safety

Docs-only proposed update to existing issue/spec, no DB/rollout required. No constant changed. No local test executed; no live/provider/remote/demo access. Reuse the one canonical #34/#77 review. For invalid/denied requests preserve typed refusal plus the exact no-effect assertion actually supported; do not claim zero provider writes after revoke of an uploaded reservation, because accepted byte-hop boundary permits unsealed writes.
