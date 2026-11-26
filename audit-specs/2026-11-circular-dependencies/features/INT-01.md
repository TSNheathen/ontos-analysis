<!-- ontos-circular-dependencies:2026-11:INT-01 -->
# INT-01 — Obnova jobů, lost ACK, retry a reconciliation bez cyklického recovery

**EXTERNAL_ONLY / NO ASSIGNMENT — scope přesunut.** Textový parent [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39). Tento issue zůstává traceability reference; žádný samostatný worker, analýza, test, review ani fix proposal v #39.

Canonical audit owners: [#18](https://github.com/TechsioCZ/ontos-analysis/issues/18) (audit/2026-11-privacy-tenant-controls). Symmy effect DAG, original request, lost ACK, lock/retry a settlement je jedna state machine v #18.

[Závazný routing v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/control/cross-audit-routing-v2.json) — obsahuje každé původní leaf/case ID a úplné znění, cílový issue a branch. [Původní neměnná specifikace](https://github.com/TechsioCZ/ontos-analysis/blob/15111e6c99affc19ba9644b09b491befcf8b8c1e/audit-specs/2026-11-circular-dependencies/features/INT-01.md) pouze historie/coverage, ne execution.

| Owner | Leaf IDs | Case IDs |
|---|---|---|
| #18 | INT-01-T01, INT-01-T02, INT-01-T03, INT-01-T04, INT-01-T05, INT-01-T06, INT-01-T07 | INT-01-C01, INT-01-C02, INT-01-C03, INT-01-C04, INT-01-C05, INT-01-C06 |

#39 pouze použije kompatibilní immutable receipt v #41/#42/#103; chybí-li, PENDING_EXTERNAL, nikdy nevracet do fronty. Žádné změny Ontos, žádný demo blocker ani nativní issue relations. NOT_RUN není PASS.


## Administrativní uzavření — PO 26. 11. 2026
**CLOSED / NOT_PLANNED — TRANSFERRED_SCOPE**, nikoli implemented ani dokončená analýza. Scope se nadále zpracuje pouze v [#18](https://github.com/TechsioCZ/ontos-analysis/issues/18) dle účinných routing v1/v2; žádný samostatný assignment/test/fix v #39. Uzavření reference nedokládá PASS, SEALED, vyřešení vady ani product closure. Nativní vztahy a labels beze změny.
