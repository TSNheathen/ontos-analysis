# Runs — oddělené běhy auditu

Jeden běh má jeden `run_id`, pinned `ontos/main` SHA, `ontos-analysis` SHA, snapshot specifikací a digest source inventory. Run nelze tiše přepnout na nový main.

## Povinné soubory vytvořené až při spuštění

```text
runs/<run_id>/
  control/
    baseline.json
    merge-ledger.json
    source-registry.json
    issue-coverage.json
    environment-preflight.json
    acceptance-matrix.json
    batch-ledger.json
    findings-reconciliation.json
    root-verdicts.json
  tasks/<batch_id>/
    assignment.json
    result.json
    review.json
    evidence/...
  tests/
    e2e-evidence.json
    test-log-index.json
  sources/...
  report/
    index.html
    validation.json
```

- `tasks/<batch_id>` musí odpovídat explicitně přidělenému konečnému balíku; každý task má právě jednoho aktivního workera.
- Jeden primární průchod; u kritických závěrů jedno nezávislé review; nejvýše jedno cílené doplnění, jeden technický resume s checkpointem.
- `SEALED` ≠ `PASS`. `BLOCKED` se samo nerequeueuje. Chybějící E2E = `NOT_RUN`/`BLOCKED`, nikoliv nový automatický child issue.
- Po změně kódu na main proveď impact analýzu a pouze potřebná delta scénářů; povinná finální post-merge E2E gate musí být nově prokazatelná na finálním baseline.
- Žádný pracovní task ani samotný audit neuzavírá issues v OntOS a nevytváří další issues v ontos-analysis.
