# Šablony a kontrakty výstupů tasků

Každý přidělený batch musí mít auditní `assignment.json` a `result.json` v `runs/<run_id>/tasks/<batch_id>/`.

## assignment.json (minimální pole)

```json
{
  "run_id": "<run_id>",
  "baseline_id": "<pinned SHA>",
  "batch_id": "<id>",
  "scope_version": 1,
  "task_issue": "TechsioCZ/ontos-analysis#<n>",
  "product_issues": [],
  "case_ids": [],
  "producer_consumer_boundaries": [],
  "source_fingerprints": [],
  "non_goals": [],
  "dependencies": [],
  "attempt_budget": {
    "primary_passes": 1,
    "independent_reviews": 1,
    "targeted_followups": 1,
    "technical_resumes": 1
  },
  "stop_condition": "<přesná podmínka>"
}
```

## result.json (minimální pole)

```json
{
  "run_id": "<run_id>",
  "batch_id": "<id>",
  "state": "SEALED",
  "cases": [],
  "evidence_refs": [],
  "findings": [],
  "contradictory_evidence": [],
  "unverified": [],
  "blocker": null,
  "resume_trigger": null,
  "source_recheck": []
}
```

V reálném výsledku použij `PLANNED`, `RUNNING`, `REVIEW`, `SEALED` nebo `BLOCKED`. `SEALED` je kvalita dokončení analytického posouzení, nikoli automaticky úspěšný E2E test. Každý `case_id` nese `E2E_NATIVE`/`E2E_PROVIDER_SANDBOX`/`INTEGRATION`/`CONTRACT`/`UNIT`/`STATIC`/`DOCUMENT_REVIEW` a samostatný `PASS`/`FAIL`/`BLOCKED`/`NOT_RUN`/`NOT_APPLICABLE`. Uveď skutečný command, code/test SHA, assertions a nahrazené vs reálné hranice.

Reviewer přidá samostatný `review.json` s jednou kvalifikovanou kontrolou kritických claimů, aniž by znovu spouštěl celý batch.
