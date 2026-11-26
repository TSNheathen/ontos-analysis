<!-- ontos-analysis:template-bootstrap-ownership:CORE-02:2026-11-25 -->
# CORE-02 — Automatické založení portálového přístupu a atribuce

**Scope status: EXTERNAL_HANDOFF_ONLY — NO ASSIGNMENT / NO TEST / NO FIX PROPOSAL IN #38.**

## ZÁVAZNÉ směrování scope po deduplikaci — 26. 11. 2026
**EXTERNAL_ONLY** — attributionOf semantics #27; enrollment/claim/grant reachability a idempotency #102. Rozlišit skutečný actor/target; žádný fake human. #27 přebírá enrollment trace z #102.
Autoritativní [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/cross-audit-routing.json). Toto pravidlo superseduje širší historické zadání, nadřazené texty i původní case seznam. Only local IDs may be assigned; přesunutý scope se nikdy znovu neanalyzuje, netestuje, nenavrhuje ani nereviewuje v #38. Handoff není hard wait; vyžaduj kompatibilní fingerprint a konkrétní assertion; PENDING_EXTERNAL / RECEIVED_COMPATIBLE / STALE_OR_MISSING / CONFLICT, nikoli PASS. Žádné zápisy do jiné branch při runu ani autoaktivace PARK/LATER. Demo inaccessible, non-gating. Zachovat skutečné MicroVertical ownership.

**Převzaté IDs:**
- [#27 — root #12](https://github.com/TechsioCZ/ontos-analysis/issues/27) · [`audit/2026-11-privacy-tenant-controls`](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls) : `CORE-02-T01`, `CORE-02-T03`, `CORE-02-T05`, `CORE-02-T06`, `CORE-02-E01`
- [#102 — root #39](https://github.com/TechsioCZ/ontos-analysis/issues/102) · [`audit/2026-11-circular-dependencies`](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-circular-dependencies) : `CORE-02-T02`, `CORE-02-T04`, `CORE-02-E02`, `CORE-02-E03`, `CORE-02-E04`

Původní podrobný brief je zachován [v immutable source commitu](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-02.md); není samostatně spustitelný.

Tento issue zůstává pouze jako dohledatelný handoff. Nezařadit do lokálních runnable tasks ani E2E denominatoru #38. Koordinátor #90 zaznamená external disposition a odkazy, nikoli nový PASS/SEALED pro produkt. Žádné samostatné spuštění z původního briefu.


## Administrativní uzavření — PO 26. 11. 2026
**CLOSED / NOT_PLANNED — TRANSFERRED_SCOPE**, nikoli implemented ani dokončená analýza. Scope se nadále zpracuje pouze v [#27](https://github.com/TechsioCZ/ontos-analysis/issues/27), [#102](https://github.com/TechsioCZ/ontos-analysis/issues/102) dle účinných routing v1/v2; žádný samostatný assignment/test/fix v #38. Uzavření reference nedokládá PASS, SEALED, vyřešení vady ani product closure. Nativní vztahy a labels beze změny.
