# Boundary coverage (not product verdicts)

| Boundary | coverage_state | Limits |
|---|---|---|
| Core asset / Shell transport / Catalog assignments | VERIFIED | Static local ownership mapping; compiled positive chain inherited CI |
| Hosted operation exact receiver triple | VERIFIED | Static registration match; mixed-version execution NOT_RUN |
| Global graph and release | PENDING_EXTERNAL | #41 and #42 independent receipts missing |
| Common access/disclosure/revoke | PENDING_EXTERNAL | #34 audit receipt missing; direct product CI stays separate |
| Content authorized consumer | NOT_IMPLEMENTED_DOWNSTREAM | #1456 Core owner handoff, not fake Catalog identity |
| Document-owner→D21→D22 | NOT_IMPLEMENTED_DOWNSTREAM | No concrete approved document type/form found; conditional positive chain N/A |
| ATTACHMENT transport | OUT_OF_SCOPE | #1668 LATER; no new producer |
| Storefront render/cache | OUT_OF_SCOPE | #1574/#1577, #1572/#1576 |
| Capability adoption | OUT_OF_SCOPE | Existing #1553, stale-doc correction canonical FIX-T05 |
| Privacy/retention/backup | OUT_OF_SCOPE | Separate approved owner decisions; no automatic destructive action |

VERIFIED here means the scoped static mapping, not runtime or deployment readiness. Demo is non-gating.
