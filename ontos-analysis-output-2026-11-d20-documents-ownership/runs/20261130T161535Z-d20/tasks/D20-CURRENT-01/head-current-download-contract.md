# HEAD / Current / GET — e204e62807a2485f962dc83b3a79d1ef7b24a288

Assume a freshly allowed request and a valid sealed ready row. This is static contract consequence, not a new runtime result.

| Provider fact | HEAD | Current | GET clean completion |
|---|---|---|---|
| Same size/hash, recorded stable pin | 200 | AVAILABLE revision=1 | may verify |
| Same size, different hash, changed pin | 200 | CURRENT_UNVERIFIED | must not cleanly complete as original |
| Same size, different hash, absent/reused recorded pin | 200 | may be AVAILABLE | must not cleanly complete as original |
| Same original bytes, different stable pin | 200 | CURRENT_UNVERIFIED if old pin recorded | may verify |
| Different size | 503 | CURRENT_UNVERIFIED | full read may prove mismatch/422, not guess |
| Provider 404 for existing row | 503 | CURRENT_UNVERIFIED, not ABSENT | unavailable, not Core absence |
| Provider unavailable | 503 | UNAVAILABLE | unavailable/abort |
| Permission revoked before request | refused | refused whole call | refused before protected bytes |

Authority and paths: asset-current.ts:98–121; verified-read.ts:189–255,358–414; download.ts:70–119; Shell api/index.ts:2937–3007. #34/#77 receipts own runtime assertions. Exact-SHA CI supporting cases are indexed separately; pinless/healthy restore is not inferred passed from the changed-pin case.
