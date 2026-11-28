# D20: implementace, kontrakty a ownership

Tento balík zadává kontrolu implementované části [Ontos #1428](https://github.com/TechsioCZ/ontos/issues/1428). **Pracuje se v ontos-analysis; produkt se čte z ontos.** Zdrojový produkt se v tomto programu nemění.

Začni [PROCESS.md](PROCESS.md) a [SOURCE-BASELINE.md](SOURCE-BASELINE.md); operátorský vstup je [initial-prompt-d20-documents-ownership.md](../../initial-prompt-d20-documents-ownership.md). Úplné zadání je [UMBRELLA.md](UMBRELLA.md). [Show-me HTML](show-me-d20-documents-ownership.html) funguje jako jeden soubor offline; stáhni jej a otevři v prohlížeči.

Přípravný stav **NOT_STARTED**. 11 tasks, 92 leaves, 81 cases. Převzatá CI evidence je označená původem; během přípravy se produktové testy nově nespouštěly.

| Task | Child | Scope |
|---|---|---|
| D20-CTRL-01 | [105](https://github.com/TechsioCZ/ontos-analysis/issues/105) | Baseline, autorita požadavků a směrování existující práce |
| D20-ID-01 | [106](https://github.com/TechsioCZ/ontos-analysis/issues/106) | Kanonická identita Media Assetu, metadata a Launch V1 bez druhého dokumentového modelu |
| D20-INGEST-01 | [107](https://github.com/TechsioCZ/ontos-analysis/issues/107) | Upload intent, potvrzení bytes a reconciliation schválené implementace |
| D20-AUTH-01 | [108](https://github.com/TechsioCZ/ontos-analysis/issues/108) | Reconciliation autorizačních hranic a transportních výjimek |
| D20-CURRENT-01 | [109](https://github.com/TechsioCZ/ontos-analysis/issues/109) | Pravdivost Current V1, technické piny a dokončení ověřeného downloadu |
| D20-CATALOG-01 | [110](https://github.com/TechsioCZ/ontos-analysis/issues/110) | Catalog Current binding, přesné owner odpovědi a zachování assignment historie |
| D20-BOUNDARY-01 | [111](https://github.com/TechsioCZ/ontos-analysis/issues/111) | Core/Shell/Catalog hranice a oddělené ownership handoffy Content, Communications a Privacy |
| D20-OPS-01 | [112](https://github.com/TechsioCZ/ontos-analysis/issues/112) | Provider assumptions, neměnnost objektů a provozní hranice důkazů |
| D20-PROOF-01 | [113](https://github.com/TechsioCZ/ontos-analysis/issues/113) | Native evidence, CI coverage a uzavíratelnost jednotlivých Ontos issues |
| D20-FIX-01 | [114](https://github.com/TechsioCZ/ontos-analysis/issues/114) | Meta-analýza kontraktů a nejmenší owner-correct návrhy oprav |
| D20-REPORT-01 | [115](https://github.com/TechsioCZ/ontos-analysis/issues/115) | Nezávislé review, show-me HTML a uzavření analytického běhu |

Core Media je Core schopnost; Catalog/Content/Communications drží vlastní business význam a data. Společnou již přidělenou práci #34/#77/#41/#42 a další tento program nepřebírá. Demo nemá agentům být dostupné a není podmínkou uzavření implementovaných Ontos issues.

Root struktura je v [root-structure.txt](root-structure.txt), tabulková mapa pro vlastní script v [parent-child-map.tsv](parent-child-map.tsv). Žádné native issue vazby nebyly vytvořené.
