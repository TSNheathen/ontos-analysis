<!-- ontos-circular-dependencies:2026-11:CRT-02 -->

# CRT-02 — Portal enrollment, B2B pozvánka, Guest context a opakování nákupu

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P1 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/CRT-02.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/CRT-02/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Main CCC production layers deklarují unavailable invitation proof delivery, RepeatCart a purchase context ports; missing provider != circularity. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
CCC/Portal Auth, Party, Cart, Communications/transport; Core auth. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/api/commerce-customer-context-production-layers.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/shared/domain/history-action-ports.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/shared/portal-auth-contracts.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-cart/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/email-delivery/`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#324](https://github.com/TechsioCZ/ontos/issues/324), [ontos#325](https://github.com/TechsioCZ/ontos/issues/325), [ontos#328](https://github.com/TechsioCZ/ontos/issues/328), [ontos#332](https://github.com/TechsioCZ/ontos/issues/332), [ontos#341](https://github.com/TechsioCZ/ontos/issues/341), [ontos#1392](https://github.com/TechsioCZ/ontos/issues/1392), [ontos#1412](https://github.com/TechsioCZ/ontos/issues/1412), [ontos#1419](https://github.com/TechsioCZ/ontos/issues/1419), [ontos#1420](https://github.com/TechsioCZ/ontos/issues/1420), [ontos#253](https://github.com/TechsioCZ/ontos/issues/253). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **CRT-02-T01** — Trace enrollment invite/create proof→send→claim→activate binding/session; first principal/profile/permission vs final login; no fake human author. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CRT-02-T02** — Identify unavailableCounterpartyInvitationProofDeliveryLive and actual alternative wiring, provider owner, per-operation scope and after-commit delivery; absence isn't denial. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CRT-02-T03** — Trace Guest session/subject without fabricated Profile, retail account enrollment/recovery and current Market independence; no implicit claim/permission union. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CRT-02-T04** — Trace repeat cart from historical accepted snapshot→new Cart identity→current validation; unavailableRepeatCartOwnerLive, history read must not require already created Cart. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CRT-02-T05** — Separate account security/transactional communications from optional marketing/tenant template policy; coordinate parallel template/Privacy audits, no scope takeover. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CRT-02-T06** — Trace retry/resend/expired proof, double claim, delivery lost ACK, partial binding and original audit provenance. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CRT-02-T07** — Propose narrow owner public ports and staged state/recovery, correct availability diagnostics; future functionality remains roadmap-gated. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**CRT-02-C01**
- Given New B2B invite, no target session
- When create
- Then valid pending invite without already active binding.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CRT-02-C02**
- Given Delivery provider unavailable
- When send/retry
- Then typed unavailable, existing invite retained.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CRT-02-C03**
- Given Valid proof
- When claim
- Then bind once, replay no widened grant.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CRT-02-C04**
- Given Guest browsing
- When resolve context
- Then no fake profile/login.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CRT-02-C05**
- Given Accepted history + no new cart
- When repeat intent
- Then creates new Cart only via owner when available.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CRT-02-C06**
- Given Market retired
- When account recovery/history
- Then no unrelated purchasing gate.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.
