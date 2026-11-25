<!-- ontos-circular-dependencies:2026-11:ASR-01 -->

# ASR-01 — Sortiment, Customer Groups, členství a first rule

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P1 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/ASR-01.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/ASR-01/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Assortment závisí na Catalog a CCC; ověřit rule creation nezávisle na budoucí eligibility výsledku. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Assortment, CCC, Catalog, Market, Symmy. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/assortment/shared/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/assortment/src/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/shared/apis/effective-customer-group-membership-set-v1.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/catalog/shared/apis/assortment-product-classification-v1.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:docs/contexts/assortment/CONTEXT.md`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#692](https://github.com/TechsioCZ/ontos/issues/692), [ontos#333](https://github.com/TechsioCZ/ontos/issues/333), [ontos#346](https://github.com/TechsioCZ/ontos/issues/346), [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094), [ontos#1215](https://github.com/TechsioCZ/ontos/issues/1215). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **ASR-01-T01** — Mapovat rule/binding/boundary/revision owner, selectors, Catalog classification, CCC Group/Membership, Market tuple a Storefront context. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ASR-01-T02** — Trace first group create, membership assign, first assortment rule/create-applicability-binding a Current decision, operation-specific prerequisites. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ASR-01-T03** — Prověřit exact classification/group set completeness a důkaz absence: prázdná relevantní množina vs unknown provider; nepoužít finální assortment decision pro vytvoření group/rule. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ASR-01-T04** — Rozebrat Symmy import rule/assignment a source receipts; first product/group source correlation až po jejich owner create. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ASR-01-T05** — Trace guest/non-group/explicit group branches, disabled optional capability versus required unavailable; oddělit local admin read od purchase evaluation. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ASR-01-T06** — Prověřit race membership/market revision/retirement a currentness; nevracet false stale kvůli nesouvisejícímu owner change. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ASR-01-T07** — Navrhnout minimal contract split a staged configuration; tenant policy v owning doméně, žádný Central policy engine. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**ASR-01-C01**
- Given Platný product/group existují
- When first rule/binding create
- Then bez výsledné assortment eligibility.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**ASR-01-C02**
- Given Guest bez membership
- When eligible read
- Then použije definovanou guest branch, žádný fake group.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**ASR-01-C03**
- Given Group provider offline
- When group-dependent decision
- Then unavailable, ne complete empty set.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**ASR-01-C04**
- Given Catalog classification changed
- When stale rule result
- Then revalidate material evidence.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**ASR-01-C05**
- Given Symmy partial group import
- When retry
- Then owner receipt retained, žádný duplicate assignment.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**ASR-01-C06**
- Given Market offline
- When unrelated authorized admin read
- Then funguje pokud market evidence není nutná.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.
