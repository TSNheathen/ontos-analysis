<!-- ontos-analysis:template-bootstrap-ownership:ARCH-01:2026-11-25 -->
# ARCH-01 — Samostatné MicroVertical ownership, dependency a failure isolation

**Scope status: EXTERNAL_HANDOFF_ONLY — NO ASSIGNMENT / NO TEST / NO FIX PROPOSAL IN #38.**

## ZÁVAZNÉ směrování scope po deduplikaci — 26. 11. 2026
**EXTERNAL_ONLY** — Globální mapy ownerů/hran/release vlastní #41/#42; #21 federované nastavení; #33 source-to-send handoff. V #38 pouze odkazy, žádný druhý arch audit.
Autoritativní [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/cross-audit-routing.json). Toto pravidlo superseduje širší historické zadání, nadřazené texty i původní case seznam. Only local IDs may be assigned; přesunutý scope se nikdy znovu neanalyzuje, netestuje, nenavrhuje ani nereviewuje v #38. Handoff není hard wait; vyžaduj kompatibilní fingerprint a konkrétní assertion; PENDING_EXTERNAL / RECEIVED_COMPATIBLE / STALE_OR_MISSING / CONFLICT, nikoli PASS. Žádné zápisy do jiné branch při runu ani autoaktivace PARK/LATER. Demo inaccessible, non-gating. Zachovat skutečné MicroVertical ownership.

**Převzaté IDs:**
- [#42 — root #39](https://github.com/TechsioCZ/ontos-analysis/issues/42) · [`audit/2026-11-circular-dependencies`](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-circular-dependencies) : `ARCH-01-T01`, `ARCH-01-T04`, `ARCH-01-T06`, `ARCH-01-E01`, `ARCH-01-E02`, `ARCH-01-E03`, `ARCH-01-E04`
- [#41 — root #39](https://github.com/TechsioCZ/ontos-analysis/issues/41) · [`audit/2026-11-circular-dependencies`](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-circular-dependencies) : `ARCH-01-T02`
- [#33 — root #12](https://github.com/TechsioCZ/ontos-analysis/issues/33) · [`audit/2026-11-privacy-tenant-controls`](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls) : `ARCH-01-T03`
- [#21 — root #12](https://github.com/TechsioCZ/ontos-analysis/issues/21) · [`audit/2026-11-privacy-tenant-controls`](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls) : `ARCH-01-T05`

Původní podrobný brief je zachován [v immutable source commitu](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/ARCH-01.md); není samostatně spustitelný.

Tento issue zůstává pouze jako dohledatelný handoff. Nezařadit do lokálních runnable tasks ani E2E denominatoru #38. Koordinátor #90 zaznamená external disposition a odkazy, nikoli nový PASS/SEALED pro produkt. Žádné samostatné spuštění z původního briefu.
