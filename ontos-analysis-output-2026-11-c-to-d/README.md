# OntOS — Audit C → D (listopad 2026)

Toto je **nový samostatný output kořen** pro řízený E2E-first audit vedený v [ontos-analysis #1](https://github.com/TechsioCZ/ontos-analysis/issues/1) a zadáním [initial prompt november.md](../initial%20prompt%20november.md).

- **Auditovaná codebase:** TechsioCZ/ontos; výchozí SHA se připne až při reálném běhu.
- **Auditní větev:** `audit/2026-11-c-to-d-e2e` v TechsioCZ/ontos-analysis.
- **Starý říjnový audit:** [`../ontos-analysis-output/`](../ontos-analysis-output/) — zachovat read-only jako referenční historii, nikdy nepřepisovat.
- **Tento adresář není výsledkem testů.** Samotná přítomnost struktury neprokazuje acceptance.

**Schválené task issues:** [task-index.json](task-index.json) mapuje CD-01 až CD-10 na #2–#11 v rootu #1. Každý úkol je samostatné GitHub issue, zatímco jednotlivé RLM batch artifacts jsou jednotlivé soubory pod `runs/<run_id>/tasks/<batch_id>/`.

## Struktura

```text
ontos-analysis-output-2026-11-c-to-d/
├── README.md
├── templates/
│   └── README.md                    # přesné výstupní kontrakty úkolů
└── runs/
    ├── README.md                    # pravidla run IDs, freeze a delta
    └── <run_id>/
        ├── control/                 # baseline, issues, source registry, merge ledger, batch ledger
        ├── tasks/
        │   └── <batch_id>/          # jeden ohraničený úkol, jednotlivé soubory
        │       ├── assignment.json
        │       ├── result.json
        │       ├── review.json
        │       └── evidence/        # přesné snapshots/logs, bez secrets
        ├── tests/                   # E2E matrix, skutečné příkazy a výsledky
        ├── sources/                 # zachycené autoritativní zdroje
        └── report/
            ├── index.html
            └── supporting.json
```

**Žádná nová run složka se nevytváří bez aktivace konkrétního auditu.** `<run_id>` je stabilní, bezpečný identifikátor; pro preflight a post-merge verifikaci použij rozdílné run IDs, navzájem propojené přes `baseline_id`/delta ancestry. Neslučuj výsledky z různých SHA do zdánlivě jednotného testu.

Každý task má vlastní `assignment.json` a `result.json`; pracovní agent zapisuje pouze svůj task, review jiný agent. Kanonické `control/*` a report smí finalizovat jen koordinátor. Nevyžaduj další GitHub issues kvůli jednotlivým JSON souborům.

Původních 60 ID není automaticky 60 současných chyb; starou evidenci mapuj se zachovanými identifikátory a originálními odkazy. Vždy rozliš přesný test, statický závěr a budoucí omezení.

## Bezpečnost a konec práce

Žádné změny produktu, testů, migrací, nastavení, secrets nebo vzdálených issue metadat. Jen izolované auditní artefakty; E2E pouze proti autorizovanému izolovanému prostředí. Podmínky konečného `SEALED`/`BLOCKED`, limit review a znovuotevření vymezuje [root #1](https://github.com/TechsioCZ/ontos-analysis/issues/1).
