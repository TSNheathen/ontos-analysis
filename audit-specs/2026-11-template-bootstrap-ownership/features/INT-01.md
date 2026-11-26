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

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

V2 má pro explicitně přesměrované IDs/scope přednost před v1. Před assignmentem načti [routing v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/cross-audit-routing-v2.json) a v1; v2 musí být identický ve všech třech branches. Při mismatch pozastav dotčené duplicity, nikoliv nezávislou práci. #63 přebírá jediný leaf CRT-02-T02 a case CRT-02-C02 z #102 (#39) — invitation-specific binding/readiness a po commitu dostupnost doručení; nejsou nové runnable work items. #63 ověřuje unavailableCounterpartyInvitationProofDeliveryLive, skutečnou alternativní vazbu, owner/operation scope, zachování pending invitation při nedostupném doručení, v jednom template/protected-message journey. Exact požadavky jsou v rows[].routes[].requirement. Mapuj do existujícího local leaf/case, unique assertion pouze jednou, duplicate COVERED_BY s immutable receipt. #102 nadále vlastní enrollment/claim/grant/ACK state a no-future-login; #33 common send/recipient/Privacy/retry. Dřívější v1 transfer z #63 do #102 zůstává. #79 import handoff nyní přímo #14–#18/#22/#23 v branch audit/2026-11-privacy-tenant-controls (ne #39 duplicate import traces). #38 vlastní jen template/protected-message/consumer bootstrap delta. #90 seal 23 local tasks + handoffs, žádná cizí exekuce, PENDING_EXTERNAL není hard wait/PASS. Demo non-gating; Ontos READ ONLY. Žádné nativní relations.


## Administrativní uzavření — PO 26. 11. 2026
**CLOSED / NOT_PLANNED — TRANSFERRED_SCOPE**, nikoli implemented ani dokončená analýza. Scope se nadále zpracuje pouze v [#13](https://github.com/TechsioCZ/ontos-analysis/issues/13), [#18](https://github.com/TechsioCZ/ontos-analysis/issues/18) dle účinných routing v1/v2; žádný samostatný assignment/test/fix v #38. Uzavření reference nedokládá PASS, SEALED, vyřešení vady ani product closure. Nativní vztahy a labels beze změny.
