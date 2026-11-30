# Proces prime-agenta pro D20

## 1. Cíl a zděděný proces

Zkontrolovat již implementovaný rozsah Ontos #1428: přesné požadavky, ownership kontraktů, separaci skutečných mikrovertikál, hlavní code/merge evidence a uzavíratelnost jednotlivých aktivních issues. Výstup je reprodukovatelná analýza a detailní návrhy potřebných aktualizací, nikoli nová implementace D20.

Proces přebírá bounded primary pass, evidence ledger, nezávislé kritické review, finální reconciliation a STOP z těchto skutečně přečtených předchozích větví:

- [Privacy PROCESS, f6d8c583](https://github.com/TechsioCZ/ontos-analysis/blob/f6d8c583c8e8b44395f9f2c1f5e4078884c7b5c5/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md).
- [Template/bootstrap PROCESS, 096797f7](https://github.com/TechsioCZ/ontos-analysis/blob/096797f7564687c6ceb1c3c705d3c70ef251163d/audit-specs/2026-11-template-bootstrap-ownership/PROCESS.md).
- [Circular dependencies PROCESS, 62386c26](https://github.com/TechsioCZ/ontos-analysis/blob/62386c26bd8726b64fe24dfce86aec58ab198fa6/audit-specs/2026-11-circular-dependencies/PROCESS.md).
- [Starší C→D program](https://github.com/TechsioCZ/ontos-analysis/tree/510b666c0cad9b08f3dbf9546fafb65b5efd5bb8) pouze jako provenance. Jeho širší audit, stará output cesta a native vazby se neaktivují.

## 2. Source routing a write hranice

| Role | Repozitář / prostor | Pravidlo |
|---|---|---|
| WORKING + OUTPUT | TechsioCZ/ontos-analysis, audit/2026-11-d20-documents-ownership | Specifikace a vlastní output tohoto programu. |
| SOURCE | TechsioCZ/ontos, remote main na run SHA | Read-only produkt, issue body/comments/status, PR/CI a kontrakty. |
| TEST | Oddělená disposable kopie SOURCE na stejném SHA | Jen bezpečné existující testy s izolovanými službami a syntetickými daty. |
| EXTERNAL AUDIT | Předchozí analysis branches/receipts | Pouze čtení/převzetí; žádné zápisy, přesuny práce ani takeover. |
| DEMO | Nepřístupné agentům | Bez přihlášení, žádostí o přístup, čekání nebo closure gate. |

`app/...` a produktové `docs/...` vždy patří SOURCE. Cwd analysis bez app/ není nedodaná feature. Ontos code/config/DB/issues/PR/labels/status/branches se při auditním běhu nemění. Neprovádět deployment, grant, enrollment na živém tenantovi, provider operaci s vedlejším efektem ani odeslání zprávy. Nové testy, opravy nebo migrace se navrhují v analysis, neimplementují.

Projektové soubory přiložené k chatu nebyly aktivované a nejsou automaticky povoleným programem. Nepožadovat jejich použití pro dokončení tohoto auditu; zdroj jsou repozitáře výslovně zadané uživatelem.

## 3. Autorita a hranice scope

User decision → účinné přesně scoped PO rozhodnutí/roadmap #253 a přijaté ADR → aktuální aktivní GOLD specifikace + prokázaná supersession → implementovaný main jako fakt o chování. Kód neuděluje novou business autoritu; stará patička neanuluje novější rozhodnutí. Issue body, komentáře, status, merged PR, native evidence a runtime readiness jsou odlišné důkazy.

Zaznamenaná rozhodnutí z CORE_MEDIA.md s daty 19.–23. a 26. 11. 2026 musí mít requirement mapping a dostupnou provenance. Při neřešitelném rozporu `AUTHORITY_CONFLICT`, nikoli automatický přepis kódu či vymyšlená PO odpověď. D20 má právě Core Media identity a jednu Current V1; žádný nový Documents MicroVertical, druhý store, V2+, ACL, UI, public CDN, retention/Privacy engine nebo fyzický výmaz.

Přípravná mapa: 13 otevřených issues (6 tracking parents + 7 now leaves), sedm historical closed/not_planned. Při běhu ověřit aktuální stav. NOW = aktivní scope; TRACKING = orchestrace; PARK/LATER = jen hranice/activation handoff. Neaktivovat je z příbuznosti. Historical #1431/#1437/#1438/#1439/#1440/#1441/#1444 ponechat mimo implementační denominator s odůvodněním.

## 3a. Novější zdroj a D22 owner-workload supersession (30. 11. 2026)

Nejdřív povinně přečti [PRE-RUN-DELTA-2026-11-30.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PRE-RUN-DELTA-2026-11-30.md). Preflight SOURCE baseline `cb5fb21f` je historická. Pozorovaný `e204e628` a 63 commitů/157 změněných souborů **nejsou** fixní run freeze; P0 znovu načte aktuální `main`, source/contract fingerprint a issue/comments. Nejde o blanket invalidaci všech D20 assertions; posoudit relevanci každé novější změny.

D20 původní GOLD platí mimo úzkou schválenou D22-R1/R7 deltu v [Ontos #1443](https://github.com/TechsioCZ/ontos/issues/1443#issuecomment-7253941361) a [#1446](https://github.com/TechsioCZ/ontos/issues/1446#issuecomment-7253942817): autentický document-owner workload/Core Permission, zákaz person/Catalog impersonace, existující Current V1 a Catalog port beze změny. Pozitivní document→Core→D21→D22 test je podmíněn konkrétním schváleným document typem/formou; odložený ATTACHMENT [Ontos #1668](https://github.com/TechsioCZ/ontos/issues/1668) se neaktivuje. Evidence accepted requirement není runtime PASS. Přidej `effective-authority-matrix` a conditional applicability do P0 a #113 acceptance; nevytvářej druhou suite pro #34/#77/#42. Chybějící demo není blocker. Všechny výsledky/report označ přesným run SHA.

## 4. P0 — preflight, maintenance a freeze

1. Ověř working cwd/remotes/new branch, SOURCE remote/main a izolaci kopie. Zapiš skutečné paths, SHA a clean/dirty stav; nedestruktivně zachovej uživatelské změny.
2. Ověř skutečný Prime binary, `--version`, `--help`, wrapper cwd a session/state/socket. Wrapper a jeho source syntax nejsou důkaz instalované verze. Nespouštěj cizí session, goal, heartbeat ani resume.
3. Před freeze může launcher/supervisor jednou bezpečně ověřit podporovanou aktualizaci harnessu podle skutečné instalace, ještě před dispatch workers. Aktivní auditor neaktualizuje sám sebe ani nerestartuje sdílený daemon. Žádné guessed update flags, globální reinstall, force, změny cizích sessions nebo porušení přístupových pravidel. Není-li bezpečný podporovaný postup: `UPDATE_BLOCKED`, důvod a dopad; neblokuj automaticky statickou analýzu. Auth/config se uchovává privátně, nikdy v artefaktech.
4. Založ nový `run_id` a připni SOURCE SHA, analysis HEAD, spec/routing digest, relevantní contracts/tests/build/lockfile hashes, toolchain a environment fingerprint. Po freeze se nic tiše nepřepíná na novější main.
5. Získej aktuální body/comments/status/labels z #1428–#1447 a relevantních návazností, rozhodnutí a merge metadata. Pin issue/comment updated_at nebo digest. Předchozí snapshoty jsou navigace, ne autorita budoucího běhu.
6. Ověř test environment samostatně: disposable DB/RLS/migrace, SpiceDB, odpovídající service artifacts a bezpečný local object store. Žádné remote credentials nebo živý bucket jako automatický fallback. Pro testy s vlastním bezpečným cleanupem musí preflight prokázat, že cíl je výhradně disposable store a jen artefakty daného testu; žádná produktová delete změna.

Výstup CTRL: baseline, requirements, authority decisions, merge ledger, environment/harness preflight a dedup routing. Nedostupný runtime může blokovat konkrétní execution, nikoli práci se čtením kódu a návrh přesných chybějících testů.

## 5. P1 — přiřazení konečné práce a deduplikace

Jediná startovní hard dependency je D20-CTRL-01. ID/INGEST/AUTH/CURRENT/CATALOG/BOUNDARY/OPS mohou běžet paralelně se stejným freeze. PROOF průběžně mapuje dostupné důkazy; FIX sjednocuje hotové dílčí kontrakty; REPORT finalizuje až po dispozici všech IDs. Čekání na konkrétní assertion musí být pojmenované, nikdy obecné čekání na celý peer root.

Canonical overlap se řídí skutečně přečtenými [routing v1](https://github.com/TechsioCZ/ontos-analysis/blob/096797f7564687c6ceb1c3c705d3c70ef251163d/audit-specs/2026-11-template-bootstrap-ownership/control/cross-audit-routing.json) a [v2](https://github.com/TechsioCZ/ontos-analysis/blob/62386c26bd8726b64fe24dfce86aec58ab198fa6/audit-specs/2026-11-circular-dependencies/control/cross-audit-routing-v2.json), doplněnými aktuálními scope rules:

| Canonical issue v ontos-analysis | Shared scope |
|---|---|
| #34 | Common Media upload/confirm/read/download/Current V1, links/attachments, revocation/cross-tenant/private bypass. |
| #77 | Integrity recorder, verified-read→durable failure, core.media.integrity usage a absent/ambiguous enrollment. |
| #41 / #42 | Globální graph/SCC a architektonické/private/release hranice. |
| #95 / #96 / #97 / #98 | Generic Core bootstrap / composition binding / worker isolation / admission-drain. |
| #24 | Capability adoption. Ontos #1553 je konkrétní existující product follow-up. |

Každý leaf/case má fully qualified ID, `scope_mode`, `canonical_audit_issue`, `shared_case_key` a assertion. `LOCAL_DELTA` není povolení vykonat test, který už patří canonical ownerovi. Pokud přesná assertion spadá do jeho scope, ještě před assignmentem převeď řádek na `EXTERNAL_REFERENCE`; nezaváděj druhý root-cause trace/test/fix/review.

Receipt compatibility zahrnuje SOURCE SHA (nebo schválenou dokumentovanou ekvivalenci), relevantní contract/test/build/dependency hashes, autoritu, actor/Tenant/company scope, permissions, operation, scénář/assertion, environment/provider mode a real/substituted boundary. Samotné stejné jméno testu nebo stejný počet PASS nestačí. Stará evidence bez diff review není kompatibilní.

- Kompatibilní receipt: `COVERED_BY` + evidence origin `INHERITED_EXECUTION`; převezmi přesný výsledek, nevydávej vlastní PASS.
- Neexistující receipt: `PENDING_EXTERNAL`; nepřevzít cizí práci ani nečekat na celé umbrella.
- Stará/neúplná evidence: `STALE_OR_MISSING`; uveď invalidované assertions a potřebný update.
- Rozpor: `CONFLICT`; oba důkazy, konkrétní invariant a owner k rozhodnutí.

Nový D20 není automaticky součástí předchozí tří-root kampaně #12/#38/#39. Nemění její routing ani publication/session oprávnění. Product follow-up handoff není stejné jako canonical audit assignment.

## 6. P2 — bounded primary pass

Jeden koordinátor zapisuje canonical control, ledger a report. Jeden aktivní analytik na task; workers zapisují jen do vlastních task adresářů. Nejvýše čtyři aktivní agenti celkem včetně koordinátora/reviewerů, nebo nižší skutečný limit. Žádné vnořené spawnování a žádní dva writeři téhož souboru.

Assignment obsahuje task/leaf/case IDs, přesný scope a non-goals, canonical owner, source paths/symbols, requirement refs, real existing test/filter/command/assertions, actor/scope, output paths, stop budget a blocker/resume. Není-li přesný test znám, nejdřív jej dohledat; nevymýšlet runnable command. Chybějící test zdokumentovat jako návrh, ne doprogramovat.

Před dispatch musí koordinátor zvolit konkrétní konečný time/turn/token budget podle rozsahu. Null v přípravném template není neomezené oprávnění. Lokální sdílené artefakty mají jednoho ownera v `control/internal-contract-routing.json`; ostatní tasks je přebírají. Více canonical receipts v jednom agregačním leafu se eviduje po assertions v `requested_receipts`, každý s vlastním ownerem a výsledkem. Chybějící #42 receipt nesmí získat stav z doručeného #34.

Postup leafu: source fact → invariant/contract → konkrétní trace nebo převzatá evidence → counterevidence → klasifikace → nejmenší owner-local update či no-change. Negativní case musí doložit typované odmítnutí i nulový neoprávněný write/grant/effect. Žádné plošné opakování zelených suites bez nové evidence potřeby.

## 7. Evidence a kontrakty

Oddělené dimenze:

| Dimenze | Hodnoty |
|---|---|
| task status | NOT_STARTED, ASSIGNED, IN_PROGRESS, REVIEW, SEALED, BLOCKED |
| result | PASS, FAIL, BLOCKED, NOT_RUN, NOT_APPLICABLE (vždy odůvodnit) |
| level | E2E_NATIVE, E2E_PROVIDER_SANDBOX (jen již autorizované), INTEGRATION, CONTRACT, UNIT, STATIC, DOCUMENT_REVIEW |
| origin | OWN_EXECUTION, INHERITED_EXECUTION, STATIC_OBSERVATION, AUTHOR_CLAIM, PROPOSED_CASE |
| claim_type | STATIC_OBSERVED, EXECUTED_EVIDENCE, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED |
| authority_status | REPORTED_APPROVED (záznam zdroje), VERIFIED_APPROVED (ověřená účinná autorita), AUTHORITY_CONFLICT, NOT_APPLICABLE |
| finding disposition | IMPLEMENTATION_DEFECT, SPEC_DRIFT, EVIDENCE_GAP, ENVIRONMENT_PREREQUISITE, ACCEPTED_LIMITATION, FUTURE_SCOPE, NO_CHANGE, AUTHORITY_CONFLICT |

Povinné: exact source/build/test SHA nebo ekvivalence, issue/comment/permalink, file/symbol, command/case/assertion, run/job/artifact/checksum, environment, provider a real/substituted boundary, actor/Tenant/company/permission, expected/actual, durable effect/readback, omissions a closure relevance. Zdrojový test či fixture jsou STATIC; existující CI receipt může být INHERITED_EXECUTION až po ověření původu a applicability. Test count ani exit 0 nepokrývá sám všechny AC.

Každý owner contract uvádí canonical data/policy/storage/lifecycle ownera; producer/consumer; public Action/Read/API/event a schema/version; pole a validaci včetně required/optional/null a přesné ResourceRef; actor/scope/currentness/completeness; typed failure/revoke; idempotency/retry/partial effect; writer/constraint/migration; compatibility/release/outage; minimum fix a regression IDs. Core SDK public export není private import; Shell hosting není business ownership. Business meaning/purpose/disclosure/historii nikdy nepřenášet do Core Media.

## 8. P3 — nezávislé kritické review a limit opakování

Reviewer není autor analyzovaného verdictu. Zkontroluje všechny critical/high findings, authority conflicts a close_recommended=true; ostatní závěry podle konkrétního rizika. Review nesmí znovu spustit celý produktový audit ani přezkoumávat již kompatibilní canonical receipt od začátku. Posuzuje se applicability a lokální delta.

Jeden primární pass a jedno nezávislé review; nejvýše jeden cílený supplement přesně chybějícího assertion a jeden technický resume z checkpointu. Dva pokusy nad stejnými vstupy bez nové evidence → STOP/BLOCKED. Runtime FAIL se neopakuje jen kvůli zelenému výsledku. Delta vyžaduje old/new fingerprint, materialitu a konkrétní invalidované case IDs; změna shared authorization/migrace/dependency může invalidovat test i bez změny jeho souboru. Po compaction pokračovat z ledgeru.

## 9. Produktová closure a demo

**Provedené/neprovedené testování na demu není blocker pro uzavření implementovaných Ontos issues. Agenti demo nemají a nebudou mít.** Demo vždy `required_for_implementation_closure=false`, `closure_blocker=false`; neprovedeno = `NOT_RUN/NO_AGENT_ACCESS`, cizí neověřené hlášení = `REPORTED_UNVERIFIED`. Žádný požadavek na přístup ani na provedení testu člověkem jako podmínku DEV DONE_READY.

To nepromíjí skutečný defect ani chybějící povinnou native acceptance v účinném scope. Absence reálného R2/provider průchodu se vyhodnotí vůči zaznamenanému schválenému odkladu; nevymyslet nový gate a nevydávat emulator za R2. Zelený Core Media job neznamená green celý workflow, Content/CDN ani readiness všech existujících tenantů.

Každé aktivní issue má samostatně: implemented_on_main, merge_evidence, active_acceptance_satisfied, mandatory_gaps, accepted_followups, demo=false, contract_owner, verdict a `close_recommended`. Verdicty: DONE_READY, IMPLEMENTED_WITH_ACCEPTED_FOLLOWUP, NOT_READY, INSUFFICIENT_EVIDENCE. Samotný accepted-followup status nezaručuje close; `close_recommended=true` jen pro splněný aktivní scope, doložený merge a bez aktivního blockeru. Parent posoudit podle všech aktivních dětí a vlastních cross-child invariantů. Historical not_planned nejsou must-implement. Audit nic v Ontos neuzavírá.

## 10. P4 — konsolidace, HTML a STOP

FIX sloučí findings podle ownera/invariantu/root cause/fingerprintu, vytvoří konkrétní proposed changes s exact files/symbols/contracts, validation/DB/migration/rollout/rollback/test design. Reuse existující Ontos #1553 a downstream #1456/#1409/D25; nevytvořit duplicitní mechanismus. Co je nové business rozhodnutí, zůstává PROPOSED.

REPORT ověří všechny IDs, nezávislé review, actor/scope a výsledky. Finální `report/index.html` podle [humanlayer show-me](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md): jedna kompaktní owner mapa, konkrétní kontrakty, issue verdicts, findings a důkazy; visuals vedle vysvětlení, desktop/mobile/print. Bez CDN/remote fetch/analytics. Data escapovat, filtry a keyboard ověřit, přípravný přehled jasně odlišit od skutečného audit reportu. Layout QA není product test.

Proveď finální source/authority delta check; source neposouvej potichu. Všechny work items mají disposition; task SEALED = analýza dokončena, nikoli produkt PASS. Lokální run může být uzavřen s PENDING_EXTERNAL či BLOCKED gaps a konkrétní next action. STOP, žádné auto-requeue, goals, plánovač nebo heartbeat. Ukončuj jen vlastní continuation.

## 11. Výstupní struktura

`ontos-analysis-output-2026-11-d20-documents-ownership/runs/<run_id>/` obsahuje:

- `control/`: baseline, preflight/harness/environment, source registry, requirements, decisions, merge ledger, assignment ledger, scope routing/external receipts, owner contracts, acceptance matrix/gaps, findings/reconciliation, product verdicts, unresolved, final delta, run summary.
- `tasks/<task_id>/`: assignment, leaf-results, owner-contracts, acceptance, result, review, proposed-fix a bezpečné evidence odkazy.
- `tests/`: test-log-index a redigované execution/receipt metadata. Bez secrets či produkčních payloadů.
- `report/`: index.html, report model, validation a screenshots.

Přípravné templates v control/ nejsou výsledky auditu. `actual_run_id=null`, `audit_status=NOT_STARTED` až do skutečného P0. Root structure jen text, žádné native vazby.

## 12. Ověřená source syntax operátorského spuštění

Z checkoutu **této nové branche** nejprve ověř skutečný wrapper/binary; wrapper vždy mění cwd do vlastního adresáře:

```bash
./prime-agent.sh --version
./prime-agent.sh --help
```

Pokud skutečná nápověda potvrzuje rozhraní a preflight souhlasí, explicitní nový vstup:

```bash
./prime-agent.sh --print < initial-prompt-d20-documents-ownership.md
```

Syntax --print a stdin je ověřená v [args.rs](https://github.com/TechsioCZ/ontos-analysis/blob/7e196636ae505c5f478ea6351344b2fa93cc920f/prime-agent/crates/pa-cli/src/args.rs), [initial_message.rs](https://github.com/TechsioCZ/ontos-analysis/blob/7e196636ae505c5f478ea6351344b2fa93cc920f/prime-agent/crates/pa-cli/src/initial_message.rs), [mode.rs](https://github.com/TechsioCZ/ontos-analysis/blob/7e196636ae505c5f478ea6351344b2fa93cc920f/prime-agent/crates/pa-cli/src/mode.rs). Instalovaný binary ani auditní běh nebyly během přípravy tohoto balíku spuštěné. Nepřidávat guessed --goal/--resume/--autonomous/system-prompt override.

## 13. Povinné doplňující doménové review otázky

Zpracovat [QUESTIONS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/QUESTIONS.md) a `control/question-register.json` bez přidávání dalších issues či automatické změny scope. Otázky `D20-Q01`–`D20-Q13` jsou auditní review IDs (nikoli GitHub čísla); `#` používat pouze u issue referencí. Stávající počet 92 leaf tasks a 81 akceptačních cases je nezměněný.

- P0/CTRL: validovat úplnost 13/13 a jednoznačnou canonical owner assignment; ověřit, že Q08/Q09/Q11 jsou už pokryty existujícími cases/receipts, a přesně deduplikovat shared #34/#77/#42.
- P1/workers: každou přiřazenou otázku vyhodnotit jako kontraktovou kontrolu s `authority/source_sha/evidence`, `COVERED_BY_EXISTING`, `NO_CHANGE`, `PENDING_EXTERNAL`, `EVIDENCE_GAP`, `AUTHORITY_CONFLICT`, `DECISION_REQUIRED` či `FUTURE_SCOPE`. Prokázaný deficit navázat na existující leaf/case a do FIX; neprovádět druhý test, nedoimplikovat nové product requirement.
- PROOF: auditní otázka sama není aktivní Ontos acceptance ani automatický blocker closure. Skutečná nesplněná povinná acceptance či prokázaný defect zůstává samostatným blokátorem; demo vždy non-gating.
- FIX/REPORT: 13/13 položek s verdict, owner, evidence nebo pending, product impact a případným HITL; prezentovat v závěrečném offline HTML. Po review STOP, žádné auto-requeue.

