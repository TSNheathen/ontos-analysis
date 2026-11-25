<!-- ontos-circular-dependencies:2026-11:PRIV-01 -->

# PRIV-01 — Consent withdrawal, Privacy Notice a přístup před vlastním acknowledgement

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P1 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/PRIV-01.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/PRIV-01/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Odvolání nebo acknowledgement nesmí vyžadovat již dosažený cílový stav; zachovat identity a relevantní eligibility. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Privacy, CCC, Party, Core/Shell. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/privacy/src/integrations/commerce-customer-context/commerce-customer-context-consent-withdrawal.service.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/privacy/src/integrations/commerce-customer-context/commerce-customer-context-notice-subject-authority.service.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/privacy/shared/domain/privacy-consent-self-service.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/privacy/shared/domain/privacy-notice-version.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#509](https://github.com/TechsioCZ/ontos/issues/509), [ontos#1258](https://github.com/TechsioCZ/ontos/issues/1258), [ontos#1261](https://github.com/TechsioCZ/ontos/issues/1261), [ontos#1392](https://github.com/TechsioCZ/ontos/issues/1392), [ontos#1412](https://github.com/TechsioCZ/ontos/issues/1412). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **PRIV-01-T01** — Mapovat Consent scope/version, withdrawal, Notice version/acknowledgement, terms acceptance, identity/binding a actor permission jako samostatné fakta. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRIV-01-T02** — Trace portal→Privacy operation→CCC/Party owner fact reads; zkontrolovat active subject evidence a zpětné volání eligibility vyžadující consent, který se odvolává. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRIV-01-T03** — Trace notice presentation před acknowledgment, acknowledgment write a subsequent protected use; nevyžadovat předchozí acknowledgement stejné verze pro jeho čtení/potvrzení. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRIV-01-T04** — Prověřit Guest/retail/B2B a authenticated actor, revoked binding/expired session, absence of consent a exact relevant purpose; žádný falešný login nebo grant. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRIV-01-T05** — Trace state/revision/receipt a event propagation po withdrawal, duplicate/retry, unrelated permissions; historical facts retained. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRIV-01-T06** — Prověřit runtime provider unavailable a currentness; rozlišit inability ověřit identitu od neexistence consent; neodstraňovat legal guardrails. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRIV-01-T07** — Navrhnout minimal owner identity fact read a self-service operation-specific gates, versioned contracts a tests; koordinace s privacy-tenant-controls bez duplicity. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**PRIV-01-C01**
- Given Existující consent a valid identity
- When withdraw
- Then nepotřebuje consent ACTIVE po vlastním withdrawal.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRIV-01-C02**
- Given Consent již odvolán
- When retry
- Then idempotent outcome bez reinstatement.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRIV-01-C03**
- Given Nová Notice ještě neacknowledged
- When read a acknowledge
- Then autorizovaný subject může přečíst/potvrdit správnou verzi.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRIV-01-C04**
- Given Jiný subject/tenant
- When withdraw
- Then deny bez cross-scope write.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRIV-01-C05**
- Given Identity provider unavailable
- When withdraw
- Then typed inability, žádný invented proof.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRIV-01-C06**
- Given Marketing consent denied
- When unrelated oprávněný account/security read
- Then neblokuje se bez relevance.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.
