<!-- ontos-circular-dependencies:2026-11:PRM-01 -->

# PRM-01 — Pricing, Promotion, Tax, doprava a payable bez monetary cycle

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P1 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/PRM-01.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/PRM-01/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Accepted C18 monetary-first handoff; free shipping needs published basis, Shipping charge owner; future scope nepředjímat. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Pricing, Promotion, Tax, Delivery/Shipping, Checkout. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/pricing-contracts/src/domain/promotion-composition.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/pricing-contracts/src/domain/promotion-contribution.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/promotion/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/pricing/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/tax/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:docs/contexts/promotion/GLOSSARY.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:docs/contexts/tax/CONTEXT.md`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#748](https://github.com/TechsioCZ/ontos/issues/748), [ontos#790](https://github.com/TechsioCZ/ontos/issues/790), [ontos#791](https://github.com/TechsioCZ/ontos/issues/791), [ontos#793](https://github.com/TechsioCZ/ontos/issues/793), [ontos#892](https://github.com/TechsioCZ/ontos/issues/892), [ontos#894](https://github.com/TechsioCZ/ontos/issues/894), [ontos#911](https://github.com/TechsioCZ/ontos/issues/911), [ontos#933](https://github.com/TechsioCZ/ontos/issues/933), [ontos#1160](https://github.com/TechsioCZ/ontos/issues/1160), [ontos#1170](https://github.com/TechsioCZ/ontos/issues/1170), [ontos#1171](https://github.com/TechsioCZ/ontos/issues/1171), [ontos#1174](https://github.com/TechsioCZ/ontos/issues/1174). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **PRM-01-T01** — Trace exact merchandise occurrences, pre-Tax monetary basis, Promotion monetary applications/allocations a Pricing publication; Tax legal computation unit a Checkout payable distinct. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRM-01-T02** — Trace product then cart discount, NET/GROSS declared basis, material completeness, exact monetary proof před shipping; nepoužívat full shipping outcome pro vydání monetary proof. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRM-01-T03** — Trace free-shipping threshold z authoritative published post-discount basis; chybějící GROSS provider explicit unavailable, ne odhad nebo druhé odečtení. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRM-01-T04** — Trace Delivery Offer/charge owner vs Promotion entitlement, Tax shipping basis a final payable; zero charge explicit owner fact, ne infer z nároku. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRM-01-T05** — Prověřit owner-local Pricing/Promotion/Tax computation, source schema dependencies, optional/no promotion a actual adapter state; business cycle vs missing GROSS producer. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRM-01-T06** — Trace Currentness, rounding once, changed evidence, expiry, accepted history and downstream #253 gates; neaktivovat PARK/LATER. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRM-01-T07** — Navrhnout staged public evidence contracts a tests (monetary first→published basis→shipping→payable), no duplicated calculations, no unauthorized FX. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**PRM-01-C01**
- Given Monetary applications complete, no delivery chosen
- When Pricing publication
- Then publikuje merchandise, ne full payable.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRM-01-C02**
- Given GROSS threshold required, only NET known
- When shipping eligibility
- Then typed unavailable, no inferred gross.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRM-01-C03**
- Given Eligible shipping entitlement
- When Delivery charge missing
- Then payable není inferované 0.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRM-01-C04**
- Given No promotion complete absence
- When Pricing read
- Then bez nepotřebné shipping dependency.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRM-01-C05**
- Given Voucher+cart discount
- When composition
- Then benefit applied once; final publication once.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRM-01-C06**
- Given Delivery future PARK
- When owner-local test
- Then no fake end-to-end claim.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.
