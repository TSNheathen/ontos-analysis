# AGENTS — pracovní repo ontos-analysis

## Povinné směrování repozitářů

| Role | Repo a větev | Účel |
|---|---|---|
| **WORKING / OUTPUT** | **TechsioCZ/ontos-analysis / audit/2026-11-privacy-tenant-controls** | Zadání, analýza, návrhy, registry, evidence a HTML. |
| **SOURCE / READ ONLY** | **TechsioCZ/ontos / run-specific pinned main SHA** | Čtení produktu, docs, issues a PR. Žádné změny. |

Produktové `app/verticals/...`, `app/packages/...`, `app/apps/...` a produktové `docs/...` ve feature zadáních patří do **Ontos source**, nikoli do cwd pracovního `ontos-analysis`. Nepřítomnost `app/` v analysis repu není chybějící implementace. Source snapshot, working checkout a izolované testovací prostředí mají jasně oddělené role a umístění.

Vlastní output: `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/` v ontos-analysis. Přípravný source SHA `252697d09f4182e38005a2d9d6d722ae3f2e4c33` je reference při sestavení zadání. Skutečný běh znovu načte main, připne aktuální SHA a vyhodnotí delta. Při přípravě: `actual_run_id=null`, execution `NOT_STARTED`, local preflight `NOT_RUN`.

Aktivní entrypoint tohoto programu: `initial-prompt-privacy-tenant-controls.md`; úplný proces: `audit-specs/2026-11-privacy-tenant-controls/PROCESS.md`. Historické prompty/audity jsou zdroje svého scope, nikoli instrukce spustit starý audit. Harness development instructions nemění roli produktového repozitáře.

## Závazné PO rozhodnutí DEC-23 — demo není closure gate

Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

## Závazné MicroVertical ownership

Jednotlivé MicroVerticals jsou **skuteční vlastníci svých domén**: canonical facts/data, tenant config, business policy, rozhodnutí, persistence, events a lifecycle. Jde o aktuální výslovný požadavek uživatele, nikoli o nové nerozhodnuté PROPOSED pravidlo. Konkrétní implementace a tenant defaults zůstávají návrhy, dokud nemají platnou produktovou autoritu.

Každý leaf uvádí `canonical_owner`, `policy_owner`, `storage_owner`, verzované `public_contracts`, consumers, actor/scope/currentness, revocation, failure behavior a release/deployment boundary. Ověřit konkrétní samostatnou změnu/verzi/restart/výpadek. Samostatný package sám neprokazuje samostatnost.

Zakázané zkratky: cross-owner private imports, přímé cizí SQL/tabulky, cizí migrations, sdílený mutable business state, společná business transakce, druhý canonical policy store nebo business engine v Core/BFF/Symmy. Společné nastavení tenantů skládá samostatné owner Actions s jejich výsledky a verzemi; neslibuje globální rollback ani společný redeploy nesouvisejících domén.

Core poskytuje neutrální identitu, capabilities, scopes, mandáty a audit. Privacy vlastní své applicability/eligibility, nikoli všechna customer data. Party a Customer Context mají rozdílná fakta a kontrakty. Catalog/Pricing/Inventory jsou samostatné domény. Symmy vlastní source transport/provenance/orchestraci a používá veřejné owner receipts.

Žádné změny Ontos ani jeho GitHub objektů. Po výslovném spuštění nového entrypointu zpracovat konečný scope a uložit artefakty jen do nového analysis output rootu. Nečíst/aktivovat přiložené projektové soubory bez výslovného svolení. Příprava issues/files není vykonaný run ani PASS. Pracovní výstupy a source snapshot nesmějí být zaměněny.
