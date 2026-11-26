<!-- ontos-circular-dependencies:2026-11:CRT-01 -->

# CRT-01 — Cart, Quotation, purchase proposal, limits a approval staging

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/CRT-01.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/CRT-01/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Přímý manifest cyklus Cart↔CCC; zkontrolovat preapproval observation vs final candidate. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Cart, CCC, Pricing; Order downstream. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-cart/shared/apis/preapproval-cart-observation.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/shared/apis/purchase-proposal-basis.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/shared/ports/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/commerce-cart-contracts/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/commerce-cart-finalization-contracts/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/pricing-contracts/`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#329](https://github.com/TechsioCZ/ontos/issues/329), [ontos#330](https://github.com/TechsioCZ/ontos/issues/330), [ontos#792](https://github.com/TechsioCZ/ontos/issues/792), [ontos#795](https://github.com/TechsioCZ/ontos/issues/795), [ontos#898](https://github.com/TechsioCZ/ontos/issues/898), [ontos#900](https://github.com/TechsioCZ/ontos/issues/900), [ontos#901](https://github.com/TechsioCZ/ontos/issues/901), [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **CRT-01-T01** — Inventář mutable Cart/occurrences, purchase proposal basis/revision, Purchase Value, Limit policy, Approval Request/decision, final immutable Cart candidate a Quotation owner. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CRT-01-T02** — Trace first cart create/change a CCC purchasing context: zda actor/subject/market/quantity evidence nevyžaduje cart finalization. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CRT-01-T03** — Trace preapproval-cart-observation → proposal basis → limit assessment → approval request; proof final approval není prerequisite podkladu pro approval. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CRT-01-T04** — Trace freeze/approval/consumption and final candidate, quotation vs current pricing; candidate identity changed/reconfirmation explicit. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CRT-01-T05** — Trace CCC→Cart actual API imports a Cart→CCC public contract; oddělit type/package SCC od same request recursive call a transactions held across network. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CRT-01-T06** — Prověřit repeat cart/Guest claim/frozen history relevantní branch, unavailable providers, outdated approval, amount/quantity changes a partial recovery. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CRT-01-T07** — Navrhnout preapproval contract/final candidate contract separation, owner-local transition stages a cross-owner orchestration s stable IDs; aktivovat jen schválený scope. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**CRT-01-C01**
- Given Valid user/guest, no cart
- When open cart
- Then bez approval/final candidate.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CRT-01-C02**
- Given Cart requires approval
- When create proposal basis
- Then vznikne před rozhodnutím.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CRT-01-C03 — EXTERNAL_REFERENCE_ONLY** → #19 (`audit/2026-11-privacy-tenant-controls`); consume receipt, no local test.

**CRT-01-C04 — EXTERNAL_REFERENCE_ONLY** → #19 (`audit/2026-11-privacy-tenant-controls`); consume receipt, no local test.

**CRT-01-C05**
- Given CCC offline
- When dependent action
- Then typed unavailable bez fake approval.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CRT-01-C06 — EXTERNAL_REFERENCE_ONLY** → #19 (`audit/2026-11-privacy-tenant-controls`); consume receipt, no local test.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

#19 executes pending approval read, changed approval basis, approval-consumption ACK exactly once; #68 keeps Cart/CCC stage/proof chain, #91 final Order attempt. #19 uses stage receipts; #25 generic Core execution.
Keep Cart/CCC stage and SCC, proposal basis-before-approval and final candidate. C03/C04/C06 #19, T06 consumes #102 repeat/Guest claim and #19 approval state; no broad repeat/recovery audit.
[Routing v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/control/cross-audit-routing-v2.json). Local IDs: CRT-01-T01, CRT-01-T02, CRT-01-T03, CRT-01-T04, CRT-01-T05, CRT-01-T06, CRT-01-T07; local cases: CRT-01-C01, CRT-01-C02, CRT-01-C05. Other IDs are references only; exclude from assignment, test denominator and local review.
