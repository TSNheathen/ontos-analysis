# Privacy: Processing Activity, retention references a secondary use

**Auditovaný kód:** `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. **Výsledek:** 0 nových kandidátů; 8 bounded coverage chains; všechny body rules #523 (6), #525 (10), #526 (8) mají explicitní assessment. Není to whole-leaf ani runtime acceptance. Žádné produktové testy spuštěny, žádné konstanty změněny.

## Autorita a temporalita

- [#509](https://github.com/TechsioCZ/ontos/issues/509) výslovně ponechává scoped zadání v body, comments jako discovery provenance; privacy context vlastní pojmy, Accepted ADR/current app guidance execution mechanics. [#509 comment5728583180](https://github.com/TechsioCZ/ontos/issues/509#issuecomment-5728583180) označuje PR863 jako foundation, nikoli dokončení umbrella.
- [PR863](https://github.com/TechsioCZ/ontos/pull/863) je merged a merge commit je předkem pinned SHA; body odkládá skutečné Applicability/Activity/Retention governance providers a owner-native operations. Uvedené test results jsou PR provenance, ne naše spuštění.
- Fresh bodies/comments/parents/subissues #523/#525/#526 a scoped rodiče jsou uloženy v tomto adresáři. End recheck nezjistil změnu assigned body/labels/state/comments; vlastní body/updated_at se shodují s čerstvým root snapshotem. PR1210/1211 delivery metadata nepřimíchávají kód nového main.

## Co statický native trace doložil

1. [#523 pravidla1–4](https://github.com/TechsioCZ/ontos/issues/523): Activity nepřebírá duration. [Reference schema L62–74](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/shared/domain/processing-coverage.ts#L62-L74) drží ruleVersionId a scoped categories/content/Controller/applicability. [Native activation L248–292](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/persistence/processing-activity-postgres-repository.ts#L248-L292) čte owner-scoped stored prerequisites; [retention scope validation L315–447](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/domain/processing-activity-registry.ts#L315-L447) kontroluje exact reference/version/coverage, ne universal fallback.
2. [#525](https://github.com/TechsioCZ/ontos/issues/525): create je PROPOSED; public transition není coverage authority. [Actual API bindings L161–187](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/api/index.ts#L161-L187) dávají unavailable authorities. [Native transition L377–460](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/persistence/processing-activity-postgres-repository.ts#L377-L460) provede validation, lifecycle CAS a history append; [Core native transaction L1982–2037](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L1982-L2037) potvrzuje atomic settlement/failure boundary. Termination nemá owner DELETE/hold side effect v celé sledované cestě.
3. [#526](https://github.com/TechsioCZ/ontos/issues/526): [native Eligibility resolver L3023–3137](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/persistence/privacy-operation-postgres-repository.ts#L3023-L3137) navazuje intendedScope na trusted applicability receipt a stored inputs; Purpose/Version/categories nejsou automatický fallback z existence jiných dat. [Evidence builder L310–418](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/shared/domain/privacy-processing-eligibility.ts#L310-L418) a [native persist L2659–2676](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/persistence/privacy-operation-postgres-repository.ts#L2659-L2676) drží bezpečné references/currentness/outcome metadata, nikoli plný owner payload.

## Co nezůstává uzavřené

- **Dedup ONT-AUD-0050:** known Party Controller→Legal Entity reconstruction blokuje EFFECTIVE; nezaložen nový finding pod #525.
- **#523:** přesné refs nejsou důkaz combined obligations/version applicability pro existing content po catalog end/V2; starý c7 residual row325 zachován. Native decision gate vyžaduje [Current rule interval L1187–1226](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/persistence/privacy-operation-postgres-repository.ts#L1187-L1226). Actual approved producer binding chybí; nejde o nový finding.
- **#525:** Current effectivity future/backdated transition a ended-scope stop potřebují actual consumer authority. Registry read filter currentLifecycle není consumer ALLOWED. Material/non-material re-evaluation a queued irreversible consumer recheck nejsou tímto foundation certifikovány. Lifecycle event sám není proof recheck.
- **#526:** c6 operation-matching omission je stále suspicion, ne nález z libovolného test double. Activity exact category consistency neprokazuje právní necessity každého Resource/fieldu. Neprověřeny všechny collection/marketing/analytics formuláře, owner-native reads, ostatní evidence families, export/provider physical retention.

## Artefakty

- `../privacy-activity-retention.json`: 8 přesných chains, 3 leaf assessments, explicitní unresolved, source records, tests/limits.
- `code-evidence.json`: exact SHA/path/lines/quote/normalized_quote pro každý code pointer.
- `normative-rules.json`: přesné fresh body quotes pravidel.
- `source-end-observations.json`, `parent-source-comparison.json`, `prior-dedup-check.json`: temporal a dedup evidence.

**Předpoklady a hranice:** pinned code + clean read-only checkout; neodvozuji norm z GOLD/latest/code alone ani real producer z test double. Pouze audit OUTPUT writes; bez .env/DB/provider/live calls/provisioning/install/mise exec/testů/PoC/změn GitHubu. `constants_changed=[]`.
