# Provenience procesu a scoped supersession

## Přečtené zdroje v ontos-analysis

| Zdroj | Význam |
|---|---|
| [Říjnová větev](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-10-a-b-to-c-e2e) | Historický audit A/B→C, source authority, E2E a anti-loop postup. |
| [Listopadová větev](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-c-to-d-e2e) | Aktuálnější bounded C→D metodika. |
| [initial prompt november.md](https://github.com/TechsioCZ/ontos-analysis/blob/510b666c0cad9b08f3dbf9546fafb65b5efd5bb8/initial%20prompt%20november.md) | Pinned listopadový pracovní prompt. |
| [Původní prompt 12. 11.](https://github.com/TechsioCZ/ontos-analysis/blob/510b666c0cad9b08f3dbf9546fafb65b5efd5bb8/audit-reference/initial-prompt-2026-11-12.md) | Zachovaná plná metodika, evidence, E2E a HTML. |
| [Root #1 a PO dodatek 17. 11.](https://github.com/TechsioCZ/ontos-analysis/issues/1#issuecomment-6954335915) | Přesné scoped změny údržby/preflightu a evidence. |
| [Šablony výsledků](https://github.com/TechsioCZ/ontos-analysis/tree/510b666c0cad9b08f3dbf9546fafb65b5efd5bb8/ontos-analysis-output-2026-11-c-to-d/templates) | Assignment/result/review kontrakty. |
| [Run layout](https://github.com/TechsioCZ/ontos-analysis/blob/510b666c0cad9b08f3dbf9546fafb65b5efd5bb8/ontos-analysis-output-2026-11-c-to-d/runs/README.md) | Run identity, freeze/delta, vlastní output root. |
| [prime-agent.sh](https://github.com/TechsioCZ/ontos-analysis/blob/510b666c0cad9b08f3dbf9546fafb65b5efd5bb8/prime-agent.sh) | Projektový launcher s lokálním prefixem; jeho přítomnost není důkaz místní instalace. |
| [prime-agent docs](https://github.com/TechsioCZ/ontos-analysis/tree/510b666c0cad9b08f3dbf9546fafb65b5efd5bb8/prime-agent) | Deklarované harness API; skutečnou verzi/help musí ověřit preflight. |
| [Předchozí native-link helper](https://github.com/TechsioCZ/ontos-analysis/blob/510b666c0cad9b08f3dbf9546fafb65b5efd5bb8/scripts/link-c-to-d-audit-native-subissues.sh) | Vzor idempotentního připojení childů bez tichého reparentingu. Starý skript se na nové IDs nespouští. |

Nová větev byla založena z `510b666c0cad9b08f3dbf9546fafb65b5efd5bb8`. Říjnová reference při přípravě byla `7e196636ae505c5f478ea6351344b2fa93cc920f`. Historické execution výsledky nejsou readiness nového běhu.

## Převzaté procesní požadavky

Read-only Ontos source i GitHub objekty, izolované existující testy mimo skutečný produktový checkout, nový run/output root, immutable baseline, současná authority a PR metadata, finite case inventory, oba konce producer→consumer boundary, max. čtyři subagenti včetně reviewers, bez worker delegation, jeden primary pass/review a nejvýše jedno supplement/resume, stop po dvou neproduktivních pokusech, SEALED odděleně od PASS, delta jen z konkrétního changed input. Jeden konsolidovaný report a konec.

## Co je přesně nahrazeno nebo omezeno

| Historický bod | Platnost pro nový program |
|---|---|
| Říjnový zákaz návrhů oprav | Aktuální uživatel výslovně objednal detailní feature specifikace. Návrhy v analysis jsou povoleny; implementace do Ontos nikoli. |
| Přípravný CD-01/CD-02-only STOP | Nekopírovat do nového execution. Tvorba issue nic nespouští; explicitní spuštění nového entrypointu provede celý konečný scope. |
| Osm rootů a 60 findings | Historický scope, nepřenášet jako povinný nový průzkum. Deduplikovat pouze relevantní existující nálezy. |
| C17 DEV accepted by PO | Scoped historická výjimka; není univerzální Privacy acceptance ani důvod znovu otevřít C17. |
| Blanket zákaz údržby | Pouze bezpečná podporovaná lokální preflight údržba před freeze podle dodatku; ne patche harnessu nebo upgrade uprostřed běhu. |
| analysis main SHA | Běh potřebuje skutečný working audit branch HEAD; main může být doplňková reference. |
| Staré memory/resume/refine | Nová session/run identity; hotové audity ani nesouvisející memories nemaž a nespouštěj. |
| Žádné další issues | Uživatel nyní autorizoval tento konečný nový umbrella/25-child strom. Budoucí workers nemají automatickou autorizaci tvořit další. |
| Předchozí lokální preflight PASS | Je historická evidence svého run, ne PASS nového prostředí. |
| Samostatný package = nezávislost | Nedostačuje. Aktuální explicitní požadavek: actual owner data/config/policy/lifecycle, public kontrakty a independent release/failure evidence. |

V průběhu přípravy vypadlo lokální výpočetní prostředí. Publikace byla pokračována dostupným GitHub konektorem; **žádná lokální údržba harnessu ani produktové testy se tímto netvrdí**. Native GitHub sub-issue mutation není ve zpřístupněném konektoru a prohlížeč neměl přihlášenou relaci k privátnímu repozitáři; checklist/Parent odkazy a idempotentní helper jsou předány s pravdivým stavem.
