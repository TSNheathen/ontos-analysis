# Prime-agent: D20 kontrola implementace a ownership kontraktů

Zpracuj umbrella a children uvedené v `audit-specs/2026-11-d20-documents-ownership/control/issue-map.json`, přesně podle root `AGENTS.md` a `audit-specs/2026-11-d20-documents-ownership/PROCESS.md`. Nejprve D20-CTRL-01, pak paralelní nezávislé feature tasks, konsolidace důkazů, nejmenší owner-correct návrhy oprav a nezávislé review. Dokonči konečný offline HTML report a ukonči běh.

WORKING/OUTPUT: TechsioCZ/ontos-analysis na audit/2026-11-d20-documents-ownership. SOURCE: TechsioCZ/ontos, aktuální main připnutý v baseline. Produktový kód nehledat v analysis cwd. Testy jen existující a bezpečné v odděleném disposable prostředí; nepřidávat kód, testy ani migrace do produktu.

SPEC_ROOT je `audit-specs/2026-11-d20-documents-ownership/`. Všechny následující relativní cesty čti pod SPEC_ROOT, v tomto pořadí: PROCESS.md, SOURCE-BASELINE.md, control/specification.json, control/task-index.json, control/scope-routing.json a přidělené features. Přípravný snapshot a inherited CI receipt nejsou tvůj run. Vytvoř nový run_id, skutečný preflight a freeze. Historické prompts či outputs nespouštět, žádný resume starého cíle.

Před každým assignmentem deduplikuj přesná assertions s canonical audity #34/#77/#41/#42/#95–#98/#24. Při kompatibilitě pouze COVERED_BY/INHERITED_EXECUTION; při absenci PENDING_EXTERNAL, bez dalšího identického testu a bez čekání na celý peer root. D20 vlastní přesné requirement→main→merge→acceptance→closure mapování a unikátní contract delta.

Core Documents není MicroVertical; Core vlastní asset/storage/Current, business owners vlastní assignment/purpose/disclosure/historii. Zachovej Launch jedinou V1, current revision=1; žádný DMS/V2/ACL/public-CDN/delete scope. Zaznamenaná schválená rozhodnutí reconciliuj proti starším GOLD; nevydávej je automaticky za defect.

Agenti nebudou mít přístup k demu. Provedené/neprovedené demo testování není blocker uzavření implementovaných Ontos issues; demo NOT_RUN/NO_AGENT_ACCESS, required_for_implementation_closure=false, closure_blocker=false. Reálná vada nebo chybějící povinný důkaz v aktivním scope zůstává konkrétním blockerem. Vydávej doporučení, Ontos issues neuzavírej.

V každém child zpracuj všechny leaf IDs a cases s konkrétním disposition. Findings musí obsahovat exact source/symbol, owner, kontrakt, dopad, minimum návrhu a regression design. Chybí-li test/prostředí, pravdivé NOT_RUN/BLOCKED a proveditelné zadání, nikdy fake PASS.

Dodrž jeden primary pass + independent critical review, nejvýše jeden cílený supplement a jeden technický resume. Dva pokusy bez nové evidence nad stejnými vstupy znamenají STOP/BLOCKED. Na konci zkontroluj material source delta, ulož kanonický report/closure verdicts/unresolved a STOP. Žádné native vztahy issues, cross-branch writes, product mutations či automatické pokračování.

Povinně také čti `audit-specs/2026-11-d20-documents-ownership/QUESTIONS.md` a `audit-specs/2026-11-d20-documents-ownership/control/question-register.json`. Audit obsahuje 13 review otázek D20-Q01–D20-Q13, které vlastní jednotlivé children; každá musí skončit přesnou evidencí a dispozicí v reportu, bez nových formálních cases/leaf tasks. D20-Q08/Q09/Q11 jsou již pokryté existujícím scope či canonical receiptem. `#` označuje výhradně GitHub issue, nikoli pořadí otázky. Žádné nové product požadavky, PARK/LATER aktivace či duplicate execution.
