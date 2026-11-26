<!-- ontos-analysis:template-bootstrap-ownership:COM-06:2026-11-25 -->
# COM-06 — Privacy eligibility před ověřením adresy a vznikem Party

**Scope status: EXTERNAL_HANDOFF_ONLY — NO ASSIGNMENT / NO TEST / NO FIX PROPOSAL IN #38.**

## ZÁVAZNÉ směrování scope po deduplikaci — 26. 11. 2026
**EXTERNAL_ONLY** — Privacy-owned generic/source eligibility před Party a runtime wiring #32; source-to-send/last stoppable boundary #33. #38 Auth consumers využijí jejich exact receipts.
Autoritativní [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/cross-audit-routing.json). Toto pravidlo superseduje širší historické zadání, nadřazené texty i původní case seznam. Only local IDs may be assigned; přesunutý scope se nikdy znovu neanalyzuje, netestuje, nenavrhuje ani nereviewuje v #38. Handoff není hard wait; vyžaduj kompatibilní fingerprint a konkrétní assertion; PENDING_EXTERNAL / RECEIVED_COMPATIBLE / STALE_OR_MISSING / CONFLICT, nikoli PASS. Žádné zápisy do jiné branch při runu ani autoaktivace PARK/LATER. Demo inaccessible, non-gating. Zachovat skutečné MicroVertical ownership.

**Převzaté IDs:**
- [#32 — root #12](https://github.com/TechsioCZ/ontos-analysis/issues/32) · [`audit/2026-11-privacy-tenant-controls`](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls) : `COM-06-T01`, `COM-06-T02`, `COM-06-T03`, `COM-06-T04`, `COM-06-T05`, `COM-06-E01`, `COM-06-E02`, `COM-06-E03`
- [#33 — root #12](https://github.com/TechsioCZ/ontos-analysis/issues/33) · [`audit/2026-11-privacy-tenant-controls`](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls) : `COM-06-T06`, `COM-06-E04`

Původní podrobný brief je zachován [v immutable source commitu](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-06.md); není samostatně spustitelný.

Tento issue zůstává pouze jako dohledatelný handoff. Nezařadit do lokálních runnable tasks ani E2E denominatoru #38. Koordinátor #90 zaznamená external disposition a odkazy, nikoli nový PASS/SEALED pro produkt. Žádné samostatné spuštění z původního briefu.


## Administrativní uzavření — PO 26. 11. 2026
**CLOSED / NOT_PLANNED — TRANSFERRED_SCOPE**, nikoli implemented ani dokončená analýza. Scope se nadále zpracuje pouze v [#32](https://github.com/TechsioCZ/ontos-analysis/issues/32), [#33](https://github.com/TechsioCZ/ontos-analysis/issues/33) dle účinných routing v1/v2; žádný samostatný assignment/test/fix v #38. Uzavření reference nedokládá PASS, SEALED, vyřešení vady ani product closure. Nativní vztahy a labels beze změny.
