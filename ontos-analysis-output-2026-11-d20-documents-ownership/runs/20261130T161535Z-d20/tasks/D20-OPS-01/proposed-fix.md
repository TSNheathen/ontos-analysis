# OPS minimum proposals — e204e62807a2485f962dc83b3a79d1ef7b24a288

## D20-OPS-F01 — doc-only technical limit correction

Owner: Core Media docs. File `app/docs/architecture/CORE_MEDIA.md`, line 123. Requirement: #1447 BR-14/23/24. Replace only:

> The adapter writes at most 10,000 parts: an object larger than the part size times 10,000 cannot be written, reserve still accepts it, and its upload ends unavailable.

With proposed wording:

> The adapter writes at most 10,000 parts. For a known declared size it selects max(configured part size or 5 MiB, ceil(declared bytes / 10,000)); the Media byte path supplies the reserved size. Reserve refuses a declared size above the adapter's 10,000 × 5 GiB protocol envelope. These protocol bounds do not qualify deployed ingress, CPU, memory or provider quotas. Unknown-length direct port callers remain bounded by their selected part size and part count.

Evidence: s3-object-storage.ts:168–172,550–588; byte-stream.ts:175–176; upload-asset.action.ts:62–68. Existing unit `core-media-s3-object-storage.test.ts:156–161` covers dynamic sizing; it is source evidence here, not independently executed. Do not add huge-object provider tests solely for wording. Validate retained negative reserve-overflow/no-row and no new cap/state/history effect using canonical proof when needed. Rollout/rollback: doc-only patch/revert; no migration, storage move, config or constants change.

## D20-OPS-F02 — bounded provider qualification

Record actual non-secret deployment configuration and conditional-create/pin/timeout assumptions only through its authorized owner. `unsupported` is documented as race-permitting, not universally immutable; `supported` is a claim that actual provider must honor at single PUT and multipart completion. This is an assumption/qualification gap, not observed incident or automatic D20 blocker. Retain REPORTED_APPROVED real-provider/adoption follow-ups. #1553 existing adoption reference correction is FIX-owned, not duplicated.

No new cleanup, retry schedule, physical DELETE, re-pin, product size policy, scanner, centralized diagnostic store or demo test gate. All constants unchanged.
