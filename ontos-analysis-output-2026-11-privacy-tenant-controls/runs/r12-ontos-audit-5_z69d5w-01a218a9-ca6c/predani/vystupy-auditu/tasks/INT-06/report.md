# INT-06 (#18) — primary static review

**REVIEW — not sealed; no product PASS.** Pinned Ontos `a6378d3a6ae6fe4cb6a555304a23b54c9c3bab65`. The 10 local leaves are ready for review; 12 native cases are `NOT_RUN` because the environment was not provisioned. All 22 versioned incoming references map to existing local IDs, with no additional cases.

- **Independent stock rows do not currently imply independent admission.** `buildSymmyStockPlan` creates one command per resolved row, but an unresolved or out-of-policy row prevents the whole plan from being admitted. Partial processing is proposed, not an existing default.
- **A complete membership snapshot is an owner transaction.** Coded group assignments are additive; an omitted field, unproved page or invalid set must not become replacement. Keep any complete removal within the Customer Context-qualified source boundary.
- **Recover the original effect after uncertainty.** Preserve the pinned request identity and consult the current governed original attempt/receipt path. A same-key retry is not proof of non-commit. Confirmed effects stay confirmed. The pinned retry budget does not establish the imported two-unchanged-attempt policy.

See `leaf-results.json` for exact pinned locators, `owner-contracts.json` for route and dependency facts, `policy-options.json` for unapproved options, and `acceptance.json` for facility limits. #14–#16 are owner-specific source evidence only; #17 and generic graph, release, bootstrap, Composition and drain receipts remain pending. No product execution, no remote transport and no second trace.
