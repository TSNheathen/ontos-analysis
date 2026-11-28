# D20 implementation / ownership audit — jediný aktivní program této větve

Pracovní repozitář je **TechsioCZ/ontos-analysis**, branch **audit/2026-11-d20-documents-ownership**. Produktový zdroj je **TechsioCZ/ontos**, pouze čtení aktuálního main připnutého v baseline. Všechny produktové `app/` a `docs/` cesty jsou v Ontos, nikoli analysis cwd.

Aktivní vstup je `initial-prompt-d20-documents-ownership.md`; závazná specifikace je `audit-specs/2026-11-d20-documents-ownership/PROCESS.md`, `control/task-index.json` a `features/*.md`. Staré `initial prompt.md`, `initial prompt november.md`, staré outputy a harness source instrukce jsou pouze historie/provenance. Neobnovovat staré goals/sessions ani nezapojovat tuto větev automaticky do cizí auditní kampaně.

Toto je analytický program. Všechny vlastní výstupy patří do `ontos-analysis-output-2026-11-d20-documents-ownership/runs/<run_id>/`. Ontos code/config/DB/issues/PR/labels/branches, peer audit branches a jejich issues zůstávají read-only. Chybějící test či fix se detailně navrhne v analýze, neimplementuje. Bezpečné existující testy lze spustit jen v oddělené disposable kopii a izolovaném test prostředí po preflightu. Žádné skutečné zprávy, provider/live side effects, deploy nebo destructive operace. Projektové přílohy bez explicitního souhlasu neaktivovat.

Core Media / Documents je Core-owned schopnost, nikoli nová mikrovertikála. Skutečné mikrovertikály vlastní vlastní business data, policy, assignments, historii a lifecycle; komunikují veřejnými kontrakty. Nezavádět druhý Media/Document/ACL store, V2, public CDN ani delete engine.

**Agenti nemají a nebudou mít přístup k demu. Provedené nebo neprovedené demo testování není blocker uzavření implementovaných Ontos issues.** Demo NOT_RUN/NO_AGENT_ACCESS, required_for_implementation_closure=false, closure_blocker=false. Nepromíjí se skutečná vada nebo chybějící povinný Ontos acceptance důkaz. Audit jen vydává per-issue doporučení, nic v Ontos neuzavírá.

Společná canonical práce: analysis #34 Media access/runtime/Current; #77 integrity recorder; #41/#42 globální graph/release/private boundary; #95–#98 platform bootstrap/host/drain; #24 adoption. Převzít kompatibilní receipt, neduplikovat assertions/trace/test/fix/review. Chybí-li receipt: PENDING_EXTERNAL, ne takeover. Lokální práce jen unikátní D20 delta. Účinné scoped routing superseduje širší historický text, aktuální pokyn uživatele má přednost.

Jeden koordinátor vlastní ledger; jeden aktivní worker na task. Nejvýše min(4, skutečný environment limit) současní agenti **včetně koordinátora a reviewerů**, žádné vnořené spawnování. Jeden primary pass, jeden independent critical review, nejvýše jeden cílený supplement a jeden technical resume. Dva pokusy se stejnými vstupy bez nového důkazu → STOP/BLOCKED. Po compaction pokračovat z ledgeru, nespouštět znovu hotovou práci.

SEALED znamená dokončenou analýzu, nikoli produktový PASS. Result, level, origin, claim_type a scope routing jsou oddělené dimenze. Nevyvozovat runtime z GOLD/Closed/Merged nebo z přípravného HTML. Po konečném reportu STOP; žádné auto-requeue/heartbeat/schedule.

Neprovádět native parent/sub-issue/dependency vazby. Strukturou je textový parent, odkazy a `root-structure.txt`. Nevytvářet další issues/PR bez dalšího konkrétního zadání; nynější založení specifikačního balíku bylo uživatelem výslovně autorizované.

Doplňující povinné otázky: `audit-specs/2026-11-d20-documents-ownership/QUESTIONS.md` + `control/question-register.json` (D20-Q01–D20-Q13). Jede se ve stávajících 11 children, 92 leaf tasks a 81 cases; 13 review dispositions se musí propsat do závěrečného reportu. Q08/Q09/Q11 jsou existing/external coverage, nikoli nová práce. `#` znamená pouze GitHub issue číslo. Tato otázková kontrola neautorizuje nový produktový scope.
