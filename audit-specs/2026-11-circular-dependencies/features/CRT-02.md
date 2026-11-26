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
- **CRT-02-T02 — EXTERNAL_REFERENCE_ONLY** → #63 (`audit/2026-11-template-bootstrap-ownership`); žádná exekuce v #39.
- [ ] **CRT-02-T03** — Trace Guest session/subject without fabricated Profile, retail account enrollment/recovery and current Market independence; no implicit claim/permission union. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CRT-02-T04** — Trace repeat cart from historical accepted snapshot→new Cart identity→current validation; unavailableRepeatCartOwnerLive, history read must not require already created Cart. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- **CRT-02-T05 — EXTERNAL_REFERENCE_ONLY** → #33 (`audit/2026-11-privacy-tenant-controls`); žádná exekuce v #39.
- [ ] **CRT-02-T06** — Trace retry/resend/expired proof, double claim, delivery lost ACK, partial binding and original audit provenance. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CRT-02-T07** — Propose narrow owner public ports and staged state/recovery, correct availability diagnostics; future functionality remains roadmap-gated. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**CRT-02-C01**
- Given New B2B invite, no target session
- When create
- Then valid pending invite without already active binding.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CRT-02-C02 — EXTERNAL_REFERENCE_ONLY** → #63 (`audit/2026-11-template-bootstrap-ownership`); consume receipt, no local test.

**CRT-02-C03**
- Given Valid proof
- When claim
- Then bind once, replay no widened grant.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CRT-02-C04 — EXTERNAL_REFERENCE_ONLY** → #37 (`audit/2026-11-privacy-tenant-controls`); consume receipt, no local test.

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

## Cross-audit scope routing — 2026-11-26 (závazné)
Tento issue je jediný vykonavatel níže uvedených převzatých požadavků z #38. Větev `audit/2026-11-circular-dependencies`. Původní #38 IDs jsou traceability/coverage requirements **uvnitř existujících** CRT-02-T01–T07; CRT-02-C01–C06; nejsou další runnable work items. Přiřaď každý ID k jednomu existujícímu leaf/case, rozšiř jen chybějící assertion. Jeden společný native průchod/trace pro identické assertion a fingerprint, nikoli dva testy/návrhy. Když se skutečný test nedá vykonat, zapiš NOT_RUN/BLOCKED; žádný fake PASS. #12 vlastní obecnou policy/Privacy/permission/actor attribution/tenant governance; #38 pouze unikátní template/consumer delty. Přečti [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/control/cross-audit-routing.json). Závazné i při samostatném issue assignmentu. Žádný product write, PARK/LATER activation ani demo gate.
- **Převzato z [#63](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/AUTH-04.md) / `AUTH-04-T02` (leaf)** — Trace invitation owner state, grantor authority, intended recipient before Principal/Party, proof issuance/delivery a claim; odlišit target subject od executor.
- **Převzato z [#63](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/AUTH-04.md) / `AUTH-04-T05` (leaf)** — Zkontrolovat partial grant success, lost ACK, replay/claim uniqueness a recovery bez mazání committed facts; Communications nemění grants.
- **Převzato z [#63](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/AUTH-04.md) / `AUTH-04-E03` (case)** — AUTH-04-E03 Given Dvě claim volání When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then nejvýše owner-authorized effect; partial outcome pravdivý.
- **Převzato z [#73](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-02.md) / `CORE-02-T02` (leaf)** — Trace retail self-enrollment/existing account/counterparty grant through public owner Action a Core provisioning authority; identify actual caller/workload/auth context, no private cross-write.
- **Převzato z [#73](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-02.md) / `CORE-02-T04` (leaf)** — Prověřit lost ACK, replay, existing grants, disabled/revoked identity, scope conflicts; no email-based matching nebo rollback committed facts.
- **Převzato z [#73](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-02.md) / `CORE-02-E02` (case)** — CORE-02-E02 Given Unbound account bez scoped provisioning When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then no grant.
- **Převzato z [#73](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-02.md) / `CORE-02-E03` (case)** — CORE-02-E03 Given Opakovaný enrollment po lost ACK When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then stejné owner effects bez duplicate role/grant.
- **Převzato z [#73](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-02.md) / `CORE-02-E04` (case)** — CORE-02-E04 Given Cizí tenant/odvolaná grant authority When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then no mutation.
- **Převzato z [#84](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/BUS-03.md) / `BUS-03-T01` (leaf)** — Verify guest activation/owner scope; only existing contracts, no PARK/LATER new claim workflow.
- **Převzato z [#84](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/BUS-03.md) / `BUS-03-T02` (leaf)** — Map guest source receipt and exact authorized purchaser/endpoint, context vs verified identity; separate initiator/executor/recipient.
- **Převzato z [#84](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/BUS-03.md) / `BUS-03-E02` (case)** — BUS-03-E02 Given Email matches other profile When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then no auto-link or access grant.

Scope: Invitation message template/protected rendering, valid owner proof and pre-verification disclosure only. T04 pouze message handoff, nikoli vlastní claim/revoke lifecycle. Enrollment/grants/claim/ACK a source validity proofs #102; Privacy #32/#33. attributionOf semantics #27; enrollment/claim/grant reachability a idempotency #102. Rozlišit skutečný actor/target; žádný fake human. #27 přebírá enrollment trace z #102. Pouze Guest message-specific no-principal template/recipient handoff; #102 Guest/enrollment/claim context, #37 visibility/public vs account rights, #32 pre-Party eligibility, #33 recipient/retry. T04 pouze exact guest message-specific source data/recipient binding; no duplicate guest audit.. Výstup: cross-audit coverage map source_id → canonical leaf/case + evidence refs + disposition v result.json; review jen v tomto ownerovi.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

#63 owns invitation-message delivery binding/readiness and no fake successful send; #33 common transactional/marketing and retry semantics; #37 public Guest visibility. #102 retains enrollment, proof claim, bindings, account recovery, RepeatCart, no future login prerequisite.
T01/T03/T06/T07 only enrollment/claim/account recovery and RepeatCart stages, source proof creation/claim retry. T02/C02 #63; T05 #33; C04 #37. Generic send uncertainty/resend #33, message-specific rendering #63, public guest rights #37, Core attribution #27. Existing v1 imported coverage from #38 retained, no reverse duplicate.
[Routing v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/control/cross-audit-routing-v2.json). Local IDs: CRT-02-T01, CRT-02-T03, CRT-02-T04, CRT-02-T06, CRT-02-T07; local cases: CRT-02-C01, CRT-02-C03, CRT-02-C05, CRT-02-C06. Other IDs are references only; exclude from assignment, test denominator and local review.
