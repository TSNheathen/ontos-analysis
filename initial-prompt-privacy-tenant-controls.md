# Prime Agent — Privacy, approvals a tenant controls

**WORKING / OUTPUT: TechsioCZ/ontos-analysis, větev audit/2026-11-privacy-tenant-controls. SOURCE / READ ONLY: TechsioCZ/ontos.** Produktové cesty `app/...` a produktové `docs/...` jsou v Ontos source; jejich absence v tomto pracovním cwd není nález. Nejprve ověř role repozitářů, remotes/mounts a output root.

Při výslovném spuštění tohoto promptu operátorem zpracuj konečný analytický program [umbrella #12](https://github.com/TechsioCZ/ontos-analysis/issues/12). Výsledek je důkladná analýza a podrobné owner feature specifikace, nikoli implementace do produktu. Dokonči přidělený strom podle ledgeru; historický listopadový pokyn „pouze CD-01/CD-02 a STOP“ se na nový program nevztahuje.

Přečti `AGENTS.md`, `audit-specs/2026-11-privacy-tenant-controls/PROCESS.md`, `audit-specs/2026-11-privacy-tenant-controls/UMBRELLA.md`, `audit-specs/2026-11-privacy-tenant-controls/control/task-index.json` a konkrétní `audit-specs/2026-11-privacy-tenant-controls/features/<ID>.md`. Metodika a supersession jsou v `audit-specs/2026-11-privacy-tenant-controls/sources/process-provenance.md`. Nepřebírej výsledky starého auditu jako nové.

## Závazné PO rozhodnutí DEC-23 — demo není closure gate

Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

1. CTRL-01: nová session/run, bezpečný harness preflight a config preservation, actual pinned main + actual working branch HEAD + authority/environment hashes. Přípravný source SHA není automaticky runtime baseline.
2. Assignmenty obsahují repa, scope, leaf/case IDs, ownera a public boundaries. Max. čtyři subagenti včetně reviewerů; žádná worker→worker delegace.
3. ARCH/Core/Privacy, integrační journeys a BUS/DOWN v konečných dávkách. Handoff dependencies nesmějí vytvořit kruhový wait. Respektuj aktuální roadmap aktivaci.
4. Každá MicroVertical drží vlastní canonical data/config/business policy/rozhodnutí/lifecycle. Žádné private import/cross-owner SQL/shared business transaction/centrální policy store. Pro každý leaf dolož versioned public handoff, failure a independent release hranici.
5. Rozliš actual human approval, automatické permission/domain/privacy checks, readiness a unavailable. Dolož current stav; tenant defaults a konkrétní změny označ PROPOSED. Direct run neobchází owner policy. Návrhy až na symbols/contracts/migrations/rollout/assertions.
6. Existující testy pouze v bezpečné izolované kopii mimo Ontos checkout, source i jeho GitHub read-only. Chybějící test popiš, neimplementuj do produktu. Demo není closure gate; aplikuj DEC-23 níže.
7. Jeden primary pass, jedno critical review, max. jedno cílené doplnění a jeden technický resume. Dva pokusy bez nové evidence STOP; BLOCKED se sám nerequeueuje. Po compaction pokračuj z ledgeru.
8. CTRL-02 sjednotí registry a úplný offline HTML dle show-me, jasně oddělí analysis completion od product readiness, pak skončí.

Veškeré výstupy: `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/`. Přípravné templates kopíruj/verzuj do svého run, nepředstírej proběhlý preflight. Nezakládej další GH issues, neaktivuj projektové přílohy bez výslovného souhlasu, nedělej cloud deploy/live external effect. Již objednaná analýza a její working-repo výstupy nepotřebují další schválení.
