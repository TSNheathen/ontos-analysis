<!-- ontos-analysis:template-bootstrap-ownership:INT-01:2026-11-25 -->
# INT-01 — Import, synchronizace a migrace: původní autor vs executor

**Scope status: EXTERNAL_HANDOFF_ONLY — NO ASSIGNMENT / NO TEST / NO FIX PROPOSAL IN #38.**

## ZÁVAZNÉ směrování scope po deduplikaci — 26. 11. 2026
**EXTERNAL_ONLY** — Integration route setup & original author/executor/source provenance #13; domain owner import evidence #14/#15/#16/#17, batch recovery #18; #27 Core attribution, #39 #43/#44/#47/#48/#57/#58/#62 cycle-only. One owner per finding and case.
Autoritativní [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/cross-audit-routing.json). Toto pravidlo superseduje širší historické zadání, nadřazené texty i původní case seznam. Only local IDs may be assigned; přesunutý scope se nikdy znovu neanalyzuje, netestuje, nenavrhuje ani nereviewuje v #38. Handoff není hard wait; vyžaduj kompatibilní fingerprint a konkrétní assertion; PENDING_EXTERNAL / RECEIVED_COMPATIBLE / STALE_OR_MISSING / CONFLICT, nikoli PASS. Žádné zápisy do jiné branch při runu ani autoaktivace PARK/LATER. Demo inaccessible, non-gating. Zachovat skutečné MicroVertical ownership.

**Převzaté IDs:**
- [#13 — root #12](https://github.com/TechsioCZ/ontos-analysis/issues/13) · [`audit/2026-11-privacy-tenant-controls`](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls) : `INT-01-T01`, `INT-01-T02`, `INT-01-T03`, `INT-01-T05`, `INT-01-T06`, `INT-01-E01`, `INT-01-E02`, `INT-01-E04`
- [#18 — root #12](https://github.com/TechsioCZ/ontos-analysis/issues/18) · [`audit/2026-11-privacy-tenant-controls`](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls) : `INT-01-T04`, `INT-01-E03`

Původní podrobný brief je zachován [v immutable source commitu](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/INT-01.md); není samostatně spustitelný.

Tento issue zůstává pouze jako dohledatelný handoff. Nezařadit do lokálních runnable tasks ani E2E denominatoru #38. Koordinátor #90 zaznamená external disposition a odkazy, nikoli nový PASS/SEALED pro produkt. Žádné samostatné spuštění z původního briefu.
