<!-- ontos-circular-dependencies:2026-11:PRIV-01 -->
# PRIV-01 — Consent withdrawal, Privacy Notice a přístup před vlastním acknowledgement

**EXTERNAL_ONLY / NO ASSIGNMENT — scope přesunut.** Textový parent [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39). Tento issue zůstává traceability reference; žádný samostatný worker, analýza, test, review ani fix proposal v #39.

Canonical audit owners: [#29](https://github.com/TechsioCZ/ontos-analysis/issues/29) (audit/2026-11-privacy-tenant-controls), [#32](https://github.com/TechsioCZ/ontos-analysis/issues/32) (audit/2026-11-privacy-tenant-controls). Consent/Notice self-service včetně absence/withdrawal prerequisite #29; runtime provider proof #32.

[Závazný routing v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/control/cross-audit-routing-v2.json) — obsahuje každé původní leaf/case ID a úplné znění, cílový issue a branch. [Původní neměnná specifikace](https://github.com/TechsioCZ/ontos-analysis/blob/15111e6c99affc19ba9644b09b491befcf8b8c1e/audit-specs/2026-11-circular-dependencies/features/PRIV-01.md) pouze historie/coverage, ne execution.

| Owner | Leaf IDs | Case IDs |
|---|---|---|
| #29 | PRIV-01-T01, PRIV-01-T02, PRIV-01-T03, PRIV-01-T04, PRIV-01-T05, PRIV-01-T07 | PRIV-01-C01, PRIV-01-C02, PRIV-01-C03, PRIV-01-C04, PRIV-01-C06 |
| #32 | PRIV-01-T06 | PRIV-01-C05 |

#39 pouze použije kompatibilní immutable receipt v #41/#42/#103; chybí-li, PENDING_EXTERNAL, nikdy nevracet do fronty. Žádné změny Ontos, žádný demo blocker ani nativní issue relations. NOT_RUN není PASS.


## Administrativní uzavření — PO 26. 11. 2026
**CLOSED / NOT_PLANNED — TRANSFERRED_SCOPE**, nikoli implemented ani dokončená analýza. Scope se nadále zpracuje pouze v [#29](https://github.com/TechsioCZ/ontos-analysis/issues/29), [#32](https://github.com/TechsioCZ/ontos-analysis/issues/32) dle účinných routing v1/v2; žádný samostatný assignment/test/fix v #39. Uzavření reference nedokládá PASS, SEALED, vyřešení vady ani product closure. Nativní vztahy a labels beze změny.
