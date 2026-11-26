<!-- ontos-circular-dependencies:2026-11:PRIV-02 -->
# PRIV-02 — DSR, retention, Legal Hold a Privacy Measure execution

**EXTERNAL_ONLY / NO ASSIGNMENT — scope přesunut.** Textový parent [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39). Tento issue zůstává traceability reference; žádný samostatný worker, analýza, test, review ani fix proposal v #39.

Canonical audit owners: [#30](https://github.com/TechsioCZ/ontos-analysis/issues/30) (audit/2026-11-privacy-tenant-controls), [#31](https://github.com/TechsioCZ/ontos-analysis/issues/31) (audit/2026-11-privacy-tenant-controls), [#32](https://github.com/TechsioCZ/ontos-analysis/issues/32) (audit/2026-11-privacy-tenant-controls). DSR intake/export/report #30, Measure/Legal Hold/receipt/retry #31, production binding #32. Composition-wide drain #98 zůstává oddělen.

[Závazný routing v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/control/cross-audit-routing-v2.json) — obsahuje každé původní leaf/case ID a úplné znění, cílový issue a branch. [Původní neměnná specifikace](https://github.com/TechsioCZ/ontos-analysis/blob/15111e6c99affc19ba9644b09b491befcf8b8c1e/audit-specs/2026-11-circular-dependencies/features/PRIV-02.md) pouze historie/coverage, ne execution.

| Owner | Leaf IDs | Case IDs |
|---|---|---|
| #30 | PRIV-02-T01, PRIV-02-T02 | PRIV-02-C01, PRIV-02-C05 |
| #31 | PRIV-02-T03, PRIV-02-T04, PRIV-02-T06, PRIV-02-T07 | PRIV-02-C02, PRIV-02-C03, PRIV-02-C04, PRIV-02-C06 |
| #32 | PRIV-02-T05 | — |

#39 pouze použije kompatibilní immutable receipt v #41/#42/#103; chybí-li, PENDING_EXTERNAL, nikdy nevracet do fronty. Žádné změny Ontos, žádný demo blocker ani nativní issue relations. NOT_RUN není PASS.


## Administrativní uzavření — PO 26. 11. 2026
**CLOSED / NOT_PLANNED — TRANSFERRED_SCOPE**, nikoli implemented ani dokončená analýza. Scope se nadále zpracuje pouze v [#30](https://github.com/TechsioCZ/ontos-analysis/issues/30), [#31](https://github.com/TechsioCZ/ontos-analysis/issues/31), [#32](https://github.com/TechsioCZ/ontos-analysis/issues/32) dle účinných routing v1/v2; žádný samostatný assignment/test/fix v #39. Uzavření reference nedokládá PASS, SEALED, vyřešení vady ani product closure. Nativní vztahy a labels beze změny.
