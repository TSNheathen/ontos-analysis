# DOWN-04 / #37 — Primary static result: REVIEW

No product or demo execution, writes, access attempts, Git/GitHub changes or remote transport. All eight native cases are **BLOCKED — NATIVE_ENV_NOT_PROVISIONED**. Demo is **NOT_RUN — NO_AGENT_ACCESS** (DEC-23; not a closure blocker). This is not a product pass, seal or independent review.

## Findings

- **Public Guest read.** D24 approves browsing without Portal login, a Guest session, Retail binding or Counterparty grants once application verification, Current B2C Channel and exact owner visibility are established. The pin contains Registry, Catalog and Assortment components, not sufficient evidence of the exact native D24 edge or public response projection. No deployed fake-login failure is claimed.
- **Retail has a static granularity gap.** CCC asks for the exact code, but `readRetailPermissionProjection` constructs the whole launch baseline from active binding authorization. Separate binding lifecycle from independent owner-local Current code grants. Revoke only the intended code while preserving other valid grants; never recreate it from the binding.
- **B2B is different.** CCC uses Current Counterparty grant rows by code and trusted scope. Keep the receiving/management gates and no-workload-substitution invariant; delivery and enrollment/claim are separate owners.
- **Evidence limits.** No exact native Guest HTTP test, field/cache boundary or independent release and credential topology established. The named component facilities in `acceptance.json` are not executions or substitutes for native evidence.

## Coverage and handoff

`38:84:BUS-03-T05` → `DOWN-04-T08/C07` (message creates no access, claim or principal). `39:102:CRT-02-C04` → `DOWN-04-T02/C01` (same local Guest no-fake-profile/login assertion). No extra cases, no receipt inheritance. #39:#102 owns enrollment/claim and #38:#63 owns invitation delivery; same-pin #63 inbox metadata is static context only. #41 receives candidate owner edge facts, not a second global graph. Operator hold kept all exchange candidates local.

Pinned source: `a6378d3a6ae6fe4cb6a555304a23b54c9c3bab65`; analysis: `f6d8c583c8e8b44395f9f2c1f5e4078884c7b5c5`. Exact source and design citations are in `leaf-results.json` (`evidence_catalog`); `result.json` links the review package and blocking distinctions.
