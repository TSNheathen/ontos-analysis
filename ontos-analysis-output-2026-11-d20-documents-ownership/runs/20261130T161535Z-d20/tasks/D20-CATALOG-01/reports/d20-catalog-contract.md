# Catalog Current audit

Frozen source: `e204e62807a2485f962dc83b3a79d1ef7b24a288`. Analysis completed; no product write or local test.

## D20-CATALOG-01-T01
Public Catalog read calls declared assetCurrent requirement, adapter sends refs only, Shell hosts exact Core registration. No hardcoded unavailable provider remains in the inspected production binding.

## D20-CATALOG-01-T02
Catalog owns Product/Variant target, assignment identity/revisions/order/purpose/setRevision. Core owns exact MediaAssetRef and Current revision 1. target is absent from the Core request; no bytes/provider identifier returned.

## D20-CATALOG-01-T03
Core-only refs are filtered then deduped by all four identity fields. Positional zip never re-pairs swapped results. Missing entries give no evidence; surplus entries fail whole call; wrong ID/tenant/owner/type cannot be AVAILABLE in the schema-valid path.

## D20-CATALOG-01-T04
Available exact ref/revision1 maps to AVAILABLE; other states preserve kind. Call Forbidden maps every requested ref FORBIDDEN. Missing/rejected/unavailable call fails whole read. Wrong ref maps RESOURCE_MISMATCH, missing proof remains internal OWNER_CHECK_REQUIRED and public schema rejects whole read.

## D20-CATALOG-01-T05
Catalog transaction snapshot ends before Core call; second transaction re-reads same target and checks setRevision. Assign/remove/reorder increment revision; no purpose-update API in inspected persistence: purpose changes require explicit remove/assign. Empty set returns early; foreign/absent target returns not-found.

## D20-CATALOG-01-T06
Catalog read optional legalEntityScope and person subject requirement are paired. Core Current optional company receives selected company rather than tenant-wide relay. Scope is narrowing, not permission. Compiled Catalog company selection execution is absent; CI-TEST-160 uses a consumer stand-in.

## D20-CATALOG-01-T07
Catalog revision writes retain owner resource identity and historical ACTIVE/REMOVED facts. Exact frozen CI-TEST-001 proves compiled Catalog upload B does not move A assignment, explicit remove+assign changes live use, history retains A, old Core row remains ready. It does not promise perpetual bytes availability.

## D20-CATALOG-01-T08
Each canonical owner request remains separately PENDING_EXTERNAL: #34 access/disclosure, #41 global graph, #42 release. Exact frozen direct CI is available but is not those audit review receipts.

## D20-CATALOG-01-T09
Removed port/target and selected-company/whole-read-503 changes are recorded approvals, not automatically implementation defects. Authority status is REPORTED_APPROVED for implementation session decisions. Public gallery still UNVERIFIED; Document Current evidence grants neither gallery nor Content readiness.

## Evidence limits
Only C06 has exact inherited full-case execution here (CI-TEST-001). C01–C05 remain NOT_RUN at their full required scope; C05 has partial Core/SDK stand-in proof only. C07 is a documentation/scope conclusion, not gallery runtime PASS. C08 and aggregate #34/#41/#42 review receipts remain PENDING_EXTERNAL. Demo NOT_RUN/NO_AGENT_ACCESS is non-gating.
