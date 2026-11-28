# INT-01 #13 — primary static findings

**REVIEW**, not SEALED or product PASS. Read-only Ontos main pin `a6378d3a6ae6fe4cb6a555304a23b54c9c3bab65`; analysis HEAD `f6d8c583c8e8b44395f9f2c1f5e4078884c7b5c5`. No deployment revision or active tenant configuration was observed. No runtime was provisioned or used. Demo `NOT_RUN` / `NO_AGENT_ACCESS` under DEC-23, not a closure blocker.

## What the pinned source establishes

- Symmy has operator-only route enrollment: separate dry-run, apply and verify, plus token-scoped replacement and deactivation. It checks configured published operations, workload holders, route peers and retention. It neither issues a key nor verifies every owner policy; Owner source configuration can remain a separate governed Action. The clean-tenant fixture pre-seeds generic prerequisites and does not prove tenant-level setup.
- Route-context is a protected integration Read, not tenant-admin diagnostics. Fresh applicable customer admission consumes current Privacy eligibility. A valid ingress credential, a good route observation and a known owner receipt are different facts.
- Use the selected route closure. In particular do not require Pricing for an unpriced Catalog operation. Source supports conditional planning; actual native isolation and redeploy behavior remain unverified. At execution, principal/route currentness is separate from replacement of an ingress key. Exact receipt recovery does not authorize new writes.

## Proposed, not approved

A tenant-scoped, non-mutating preflight should return separate missing, denied, unavailable, incompatible, stale and unknown outcomes for the exact selected operations, plus a named owner for remediation. Preview and apply are separate; scope changes and revocations must be explicit. Proposed cadence: approve the source and material changes, automate routine in-scope processing, and review exceptions. Per-batch review is an alternative, not a Privacy exemption.

## Evidence and ownership

- [Pinned leaf results](leaf-results.json), [route inventory and contracts](owner-contracts.json), [proposed diagnostics and policy](policy-options.json), [acceptance](acceptance.json), [result and routing](result.json).
- All eight v1 imported IDs map inside existing IDs; no exact v2 imports to #13. V2 still narrows #13 to the integration route/workload/source and diagnostic seams. #95 Core enrollment, #96 generic Composition and #27 actor attribution are pending, not blockers for unique static work. #14–#18 own source effects/recovery; no second bootstrap/owner journey.
- All nine native cases are blocked and not run. Named source facilities are leads, not runtime evidence. Operator hold remains local-only; exchange observations in `result.json` are unreviewed candidates, not published receipts.
