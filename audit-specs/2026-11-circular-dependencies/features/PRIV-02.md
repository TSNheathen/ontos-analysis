<!-- ontos-circular-dependencies:2026-11:PRIV-02 -->

# PRIV-02 — DSR, retention, Legal Hold a Privacy Measure execution

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P1 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/PRIV-02.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/PRIV-02/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Oddělit intake, assessment, authorized dispatch, execution a outcome; výsledky mají vlastní owner receipts, žádné nové destruktivní akce. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Privacy a každý cílový data owner; Core Outbox. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/privacy/shared/domain/privacy-dsr.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/privacy/shared/domain/privacy-measure-handoff.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/privacy/shared/apis/measure-execution-eligibility.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/privacy/shared/apis/record-owner-execution-outcome-action.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/party-registry/src/workers/execute-privacy-measure.worker.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/privacy/api/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/src/outbox/`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#509](https://github.com/TechsioCZ/ontos/issues/509), [ontos#595](https://github.com/TechsioCZ/ontos/issues/595), [ontos#600](https://github.com/TechsioCZ/ontos/issues/600), [ontos#602](https://github.com/TechsioCZ/ontos/issues/602), [ontos#1258](https://github.com/TechsioCZ/ontos/issues/1258), [ontos#1261](https://github.com/TechsioCZ/ontos/issues/1261), [ontos#1215](https://github.com/TechsioCZ/ontos/issues/1215). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **PRIV-02-T01** — Mapovat DSR intake, verification, rights-specific decision, legal hold, retention, dispatch, target receipt, owner execution outcome a report; každý lifecycle a owner. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRIV-02-T02** — Prověřit intake bez resolved subject/applicability: unresolved request může být legitimní; execution vyžaduje skutečnou authority; nevyžadovat hotový outcome pro dispatch. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRIV-02-T03** — Trace measure-execution-eligibility → owner execution → record-owner-execution-outcome; zda receiving owner read znovu potřebuje právě dispatch outcome. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRIV-02-T04** — Trace target worker gateway.load/execute/report, exact target tenant/SLE, action fingerprint a original Composition revision; existing receipt recovery před novým effectem. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRIV-02-T05** — Zkontrolovat skutečné owner provider wiring (UnavailableLive vs real), non-applicable evidence, partial results a external obligations; no false done. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRIV-02-T06** — Prověřit hold/retention/revoke a concurrent events, retry/dead letter; žádná nová automatická destrukce, delete/rewrite history nebo broad worker privilege. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRIV-02-T07** — Navrhnout staged contracts a safe owner receipt protocol, minimal data export/projection, separate admission/finish; native test návrhy s no unauthorized effect. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**PRIV-02-C01**
- Given DSR subject unresolved
- When intake
- Then request uložen jako unresolved dle accepted scope, nikoli fake identity.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRIV-02-C02**
- Given Valid authorized dispatch
- When target execution
- Then nepotřebuje svůj budoucí outcome report.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRIV-02-C03**
- Given Receipt commit, report lost
- When retry
- Then použije original receipt bez druhého effect.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRIV-02-C04**
- Given Legal Hold platí
- When destructive measure assessment
- Then owner gate blokuje nepřípustný efekt.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRIV-02-C05**
- Given Owner unavailable
- When final report
- Then pending/blocked, ne completed.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRIV-02-C06**
- Given Foreign target scope
- When dispatch/retry
- Then deny, nulový cross-owner destructive effect.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.
