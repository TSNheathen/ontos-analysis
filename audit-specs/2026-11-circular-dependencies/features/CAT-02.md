<!-- ontos-circular-dependencies:2026-11:CAT-02 -->
# CAT-02 — Produktový batch: varianty, kategorie, ceny, sklad a readiness pořadí

**EXTERNAL_ONLY / NO ASSIGNMENT — scope přesunut.** Textový parent [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39). Tento issue zůstává traceability reference; žádný samostatný worker, analýza, test, review ani fix proposal v #39.

Canonical audit owners: [#18](https://github.com/TechsioCZ/ontos-analysis/issues/18) (audit/2026-11-privacy-tenant-controls), [#15](https://github.com/TechsioCZ/ontos-analysis/issues/15) (audit/2026-11-privacy-tenant-controls). Catalog-specific create/readiness #15; generic effect DAG, partial batch a replay #18. #16/#17 poskytují owner price/stock facts.

[Závazný routing v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/control/cross-audit-routing-v2.json) — obsahuje každé původní leaf/case ID a úplné znění, cílový issue a branch. [Původní neměnná specifikace](https://github.com/TechsioCZ/ontos-analysis/blob/15111e6c99affc19ba9644b09b491befcf8b8c1e/audit-specs/2026-11-circular-dependencies/features/CAT-02.md) pouze historie/coverage, ne execution.

| Owner | Leaf IDs | Case IDs |
|---|---|---|
| #18 | CAT-02-T01, CAT-02-T05, CAT-02-T06, CAT-02-T07 | CAT-02-C04, CAT-02-C05, CAT-02-C06 |
| #15 | CAT-02-T02, CAT-02-T03, CAT-02-T04 | CAT-02-C01, CAT-02-C02, CAT-02-C03 |

#39 pouze použije kompatibilní immutable receipt v #41/#42/#103; chybí-li, PENDING_EXTERNAL, nikdy nevracet do fronty. Žádné změny Ontos, žádný demo blocker ani nativní issue relations. NOT_RUN není PASS.


## Administrativní uzavření — PO 26. 11. 2026
**CLOSED / NOT_PLANNED — TRANSFERRED_SCOPE**, nikoli implemented ani dokončená analýza. Scope se nadále zpracuje pouze v [#18](https://github.com/TechsioCZ/ontos-analysis/issues/18), [#15](https://github.com/TechsioCZ/ontos-analysis/issues/15) dle účinných routing v1/v2; žádný samostatný assignment/test/fix v #39. Uzavření reference nedokládá PASS, SEALED, vyřešení vady ani product closure. Nativní vztahy a labels beze změny.
