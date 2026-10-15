## Summary

Repair the Party Registry integrity gaps reviewed in #737 against #179:

- Upgrade existing same-Party UNVERIFIED official identifiers during canonical Create and reviewed matching, attach exclusive claims under locks, and publish events/outbox messages only for transitions owned by the invocation.
- Reuse unchanged resolved MATCH_EXISTING cases after canonical, archive, type, alias, and claim checks. Changed evidence continues through the matching API's explicit priorCaseRef contract and creates a linked successor without rewriting prior evidence.
- Reject Party Type corrections incompatible with current or future CONTACT_PERSON_OF relationships, returning typed bounded conflict references.
- Provide one Legal-Entity-scoped customer onboarding Action that creates/reuses the Counterparty and an equivalent CUSTOMER period atomically, with authorization, audit evidence, events, outbox, and commit recovery.
- Reuse equivalent empty CUSTOMER periods independently of overlap, preventing duplicate periods and events on replay.

## Main update and review repairs

Merged current main (`3d982bf8b6eb7917ed2b3e23c05caf3769256151`), including the Tax and Privacy verticals, and adapted onboarding to its composition-aware API/client contract and native PostgreSQL test support.

Corrected the misleading successor-case mock test and added real PostgreSQL coverage of changed-evidence continuation with an explicit prior-case reference. Added unit and PostgreSQL coverage of empty-period replay. Replaced a brittle Action-count assertion with an explicit onboarding catalog assertion.

Removed obsolete lint suppressions, including the existing directives made redundant by the analyzer repair; lowered the guarded suppression ceiling from 45 to 40. Repaired the constructor analyzer's false positive for plain reference factories declared beside native Effect domain contracts; the regression includes executable-initializer and Brand-lookalike rejection controls. Enforcement remains blocking.

Serialized I18n scanning before parallel contract generation to prevent the CI temporary-entry ENOENT race. Refreshed the authorization rollout inventory hash and source revision for the new Action; enforced mode and the existing decision reference remain intact.

Addressed the fresh review findings: identifier update events use their typed subject reference; correction queries select and bound incompatible relationships in SQL without case-sensitive UUID rechecking; successor creation preserves explicit prior references and otherwise selects the newest case across lifecycle states. PostgreSQL regressions cover upper-case UUIDs, more than 32 compatible relationships, and explicit/newest prior-case lineage. Commit-recovery snapshots now order rows deterministically while retaining strict no-write assertions.

The outside-diff CodeRabbit finding is also fixed: type-correction conflict queries include transitive Party aliases in the trusted tenant before bounding and locking incompatible relationships. A real PostgreSQL regression failed before the repair and passed afterward for both retained endpoint directions, uppercase canonical UUIDs, typed conflict references, and unchanged canonical state after rejection. Audit/event/outbox no-write snapshots now order rows deterministically. All six inline findings have individual replies and are resolved; the outside-diff finding has a separate PR response because GitHub exposes no resolvable thread for it.

Latest main conflict resolution: removed duplicate imports while preserving onboarding and Privacy registrations; retained full Action-catalog comparison and explicit onboarding/Privacy assertions; regenerated the combined authorization inventory hash; adopted main’s I18n-after-generation ordering. All 23 authorization provisioning/rollout tests passed, including the real workspace baseline binding.

## Validation

Final PR head: `27fdc3195d152ae57c38e6c577562a446eb4f5c2`.

- Pre-merge head (`49211238`) GitHub CI: all 22 checks passed; deployment-only jobs skipped as expected. Includes static contracts, formatting/lint, typecheck and lint-rule tests, unit/component tests, database/migration/RLS/authorization/outbox integration, tooling/generation tests, Node and Cloudflare artifact builds, and quality guardrails.
- Pre-merge head CI run: https://github.com/TechsioCZ/ontos/actions/runs/38250347079
- Party Registry unit tests: 467 passed (74 files) after the alias correction repair.
- Party Registry PostgreSQL/SpiceDB integration: all 7 files passed after the alias correction repair and deterministic Core evidence snapshots.
- Authorization rollout contract tests: all 5 passed, including the real classified workspace inventory binding. The test validates a historical source revision using the production contract rather than requiring a self-referential current SHA.
- Latest main migrations applied successfully, including Tax.
- Pre-commit formatting/lint and pre-push workspace typecheck/contract hooks passed for the final commit.
- `git diff --check`: passed; worktree clean.

The earlier repeated local aggregate build/check run was stopped after head `25639685` complete CI passed; it is not claimed as a completed local validation. Workflow YAML parses; actionlint reports the same three unsupported native parallel/background/wait constructs in the original and updated workflow.

CI completed successfully for previous head `aac1f5bf`: all 22 checks passed. The consolidated head `27fdc3195` has an identical Git tree; its CI rerun is pending. CodeRabbit’s latest status reports a review rate limit; this is not represented as a fresh completed bot review. All addressed review threads are resolved. At the maintainer/user’s explicit request, the two outdated changes-requested reviews were dismissed with an explanation recording the resolved findings and final CI evidence. The changes-requested review blocker is cleared. GitHub reports the consolidated head as mergeable and rebaseable; its required CI checks are running. The PR has not been merged.



<!-- This is an auto-generated comment: release notes by coderabbit.ai -->

## Summary by CodeRabbit

* **New Features**
  * Added customer onboarding for counterparties, creating or reusing a counterparty and assigning a customer role with a specified validity period.
  * Matching can now verify eligible existing identifiers and report conflicts when an identifier is claimed by another party.
  * Party type correction conflicts now include references to the relationships that prevent the change.

* **Bug Fixes**
  * Improved handling of changed identity evidence and concurrent onboarding to avoid duplicate records and preserve accurate match histories.
  * Updated identifier verification events are now published when matching changes an identifier.

<!-- end of auto-generated comment: release notes by coderabbit.ai -->
## Rebase merge readiness

Consolidated the reviewed PR changes into one commit on main `3d982bf8b6eb7917ed2b3e23c05caf3769256151`, then pushed with an explicit force-with-lease bound to the previous PR head. Verified both heads have the identical Git tree `e4d1f3010466e58fcc03bc30978aae192981faa4`; this history update changes no final files. Formatting, lint, workspace typecheck, and contract hooks passed. GitHub now reports `rebaseable: true`. CI is rerunning for the new commit identity.

