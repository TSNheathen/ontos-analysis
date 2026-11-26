<!-- ontos-circular-dependencies:2026-11:ORD-01 -->

# ORD-01 — Order preparation, Pricing confirmation, Payment a commitment proof

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/ORD-01.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/ORD-01/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Příprava Bundle/Attempt vs Attempt-bound proofs; reciproční verify APIs mohou být legitimní, skutečný wait graph musí být doložen. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Order, Pricing, Cart, Payment, Inventory, Tax, CCC. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/commerce-order-contracts/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/commerce-cart-finalization-contracts/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/pricing-contracts/src/domain/commitment-confirmation.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-order/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/pricing/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/payment/shared/domain/commitment-attempt-evidence.ts`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#329](https://github.com/TechsioCZ/ontos/issues/329), [ontos#330](https://github.com/TechsioCZ/ontos/issues/330), [ontos#331](https://github.com/TechsioCZ/ontos/issues/331), [ontos#788](https://github.com/TechsioCZ/ontos/issues/788), [ontos#789](https://github.com/TechsioCZ/ontos/issues/789), [ontos#795](https://github.com/TechsioCZ/ontos/issues/795), [ontos#877](https://github.com/TechsioCZ/ontos/issues/877), [ontos#899](https://github.com/TechsioCZ/ontos/issues/899), [ontos#900](https://github.com/TechsioCZ/ontos/issues/900), [ontos#901](https://github.com/TechsioCZ/ontos/issues/901), [ontos#902](https://github.com/TechsioCZ/ontos/issues/902). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **ORD-01-T01** — Vypsat actual prepared Cart candidate, immutable Acceptance Decision Bundle, Commitment Attempt, Proof Request/Set, Confirmation, accepted Order a owner refs; exact identity/phase. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ORD-01-T02** — Trace prepared-order-pricing-binding, verify-order-commitment-binding, pricing confirmation issue/renew, finalization read; verify proof až po creation of exact Attempt; bundle hash nesmí obsahovat proof, který vyžaduje jeho hash. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ORD-01-T03** — Trace Approval revalidate/consume a prepared-order-approval-binding; source actor scope, initial proposal vs order intent; final consumption po authorized commit stage dle accepted kontraktu. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ORD-01-T04** — Trace Payment authorization/capture, Inventory protection a Tax proof stages; rozlišit required proof pro acceptance a pozdější committed effects; nepodmiňovat payment proof already Accepted Order pokud norma dovoluje Attempt. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ORD-01-T05** — Trace expiry/cancel/abort/recovery, missing proof, lost ACK, concurrent attempts, owner-specific state/receipts; nevyžadovat finální status pro jeho změnu. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ORD-01-T06** — Rozlišit pricing quotation-backed vs current-backed confirmation, immutable proofs max30s a renew bound to same unchanged Bundle/Attempt; no recursive repricing. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ORD-01-T07** — Zmapovat actual activated vs PARK/LATER #253; u neaktivované cesty pouze owner handoff/conditional finding, ne implementace. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ORD-01-T08** — Navrhnout staged protocol/owner APIs + persisted attempt/proof references, conflict/expiry, idempotent recovery a acceptance; žádný shared order DB ani central business engine. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**ORD-01-C01**
- Given Valid immutable candidate, dosud žádný Attempt
- When prepare
- Then vznikne exact Bundle/Attempt bez vlastních budoucích proofs.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**ORD-01-C02**
- Given Prepared Attempt
- When issue Pricing confirmation
- Then owner ověří exact binding, proof mimo Bundle hash.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**ORD-01-C03**
- Given Changed Bundle po confirmation
- When accept
- Then starý proof nelze použít.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**ORD-01-C04**
- Given Proof vyprší
- When renew
- Then nová confirmation pro nezměněnou Attempt/Bundle dle kontraktu.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**ORD-01-C05**
- Given Lost ACK po commit
- When recovery
- Then exact durable Order receipt, žádný duplicate charge/stock.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**ORD-01-C06**
- Given Required provider unavailable
- When commit
- Then typed failure/recoverable state bez fake proof.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**ORD-01-C07**
- Given PARK consumer není implementován
- When owner-level audit
- Then scoped handoff, žádný aktivovaný downstream.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.

## Cross-audit scope routing — 2026-11-26 (závazné)
Tento issue je jediný vykonavatel níže uvedených převzatých požadavků z #38. Větev `audit/2026-11-circular-dependencies`. Původní #38 IDs jsou traceability/coverage requirements **uvnitř existujících** ORD-01-T01/T02/T03/T04/T07; ORD-01-C01–C07; nejsou další runnable work items. Přiřaď každý ID k jednomu existujícímu leaf/case, rozšiř jen chybějící assertion. Jeden společný native průchod/trace pro identické assertion a fingerprint, nikoli dva testy/návrhy. Když se skutečný test nedá vykonat, zapiš NOT_RUN/BLOCKED; žádný fake PASS. #12 vlastní obecnou policy/Privacy/permission/actor attribution/tenant governance; #38 pouze unikátní template/consumer delty. Přečti [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/control/cross-audit-routing.json). Závazné i při samostatném issue assignmentu. Žádný product write, PARK/LATER activation ani demo gate.
- **Převzato z [#83](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/BUS-02.md) / `BUS-02-T01` (leaf)** — Verify current roadmap and actual accepted order/commit paths; distinguish Cart/Checkout candidate/decision bundle from committed Order.

Scope: Pouze Accepted Order → confirmation message immutable facts/first-use failure; #91 Order preparation/proofs/commitment, #19 approval rules, #33 intent/recipient/retry mechanics. T05 customer visibility z #37/#34; PARK contract only.. Výstup: cross-audit coverage map source_id → canonical leaf/case + evidence refs + disposition v result.json; review jen v tomto ownerovi.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Pouze Order Bundle/Attempt a proof stage; #19 v branch audit/2026-11-privacy-tenant-controls je canonical owner approval policy/consumption ACK, #68 Cart candidate stage; použij jejich compatible immutable receipts, nepřetestovávej jejich exact assertion. #83 v branch audit/2026-11-template-bootstrap-ownership je accepted-message handoff; #76 Payment-specific setup. Jedna execution/trace a fix per exact assertion.
[Manifest v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/control/cross-audit-routing-v2.json). Ontos READ ONLY; demo non-gating.
