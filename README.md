# OntOS Analysis

Metodika pro kontrolu implementace po merge do `TechsioCZ/ontos/main`. Zadej jedno umbrella issue. Prime Agent projde celý jeho strom a přes hranice modulů ověří, zda běžný uživatel dosáhne požadovaného výsledku. Výstupem je mapa vazeb, doložené nálezy a návrhy minimálních oprav pro ruční zpracování.

**Všichni agenti mají k `TechsioCZ/ontos` výhradně čtecí přístup.** Platí i pro lokální checkout, GitHub objekty a všechny spuštěné nástroje. Audit nikdy nezakládá issues. Podrobnosti jsou v [AGENTS.md](AGENTS.md).

| Umístění | Obsah |
|---|---|
| `TSNheathen/ontos-analysis/main` | Metodika, spouštěcí i vstupní prompt, prázdné šablony a Prime Agent. |
| Vlastní větev `audit/<název>` | Soubor `audit-spec.md` a očištěné výsledky v `runs/<run_id>/`. |
| Soukromé prostředí operátora | Instalace, přihlašovací údaje, relace, socket, pracovní kopie a surové logy. |

Větve s výsledky se neslučují do `main`. Vylepšení metodiky přenášej samostatně bez dat běhu.

## Nový audit — doporučený postup

1. Otevři [spouštěcí prompt](launch-prompt.md) a zkopíruj celý jeho obsah.
2. V prvním řádku nahraď `#<číslo>` číslem umbrella issue v `TechsioCZ/ontos`. To je jediný povinný vstup.
3. Předej prompt agentovi, který má terminál, může spustit Prime Agent a má bezpečně omezená oprávnění podle následující sekce.

Spouštěcí agent sám připraví čistý klon a novou větev `audit/issue-<číslo>-<UTC timestamp>` z aktuálního main, vyplní zadání, ověří instalaci a izolaci, spustí Prime Agent, vyčká na dokončení a ověří publikaci. Children ani navazující moduly nemusíš vypisovat. Není nutné ručně vytvářet branch na GitHubu, připravovat soubory ani commitovat výsledky.

[Spouštěcí prompt](launch-prompt.md) je určen pro vnějšího agenta, který audit připravuje a spouští. [initial-prompt.md](initial-prompt.md) je samostatný vstup pro koordinátora Prime Agent RLM. Metodika analýzy zůstává jediným zdrojem pravidel pro samotný audit. Pokud spuštění nebo bezpečné zveřejnění není možné, agent uvede konkrétní překážku; nebude audit nahrazovat vlastní neřízenou analýzou.

## Před prvním použitím

- Použij čistý klon analytického repozitáře. Před aktualizací starého klonu si případné potřebné relace soukromě zazálohuj mimo pracovní strom. Starší revize je verzovaly. Nikdy automaticky neobnovuj jejich cíle.
- [Launcher](prime-agent.sh) očekává lokální binárku `.prime-agent/bin/prime-agent`. Zdrojové kódy v [prime-agent/](prime-agent/) nejsou instalace. Zajisti kompatibilní lokální instalaci a profil bez přístupu pro zápis do produktu.
- Omez práva na úrovni prostředí. Pro produkt použij anonymní čtení, read-only integraci nebo bezpečný export. Pro závěrečnou publikaci poskytni koordinátorovi oddělené oprávnění pouze k `TSNheathen/ontos-analysis`. Testy a pracovníci ho nesmějí získat. Samotný prompt ani launcher oprávnění neodebírají.

## Alternativa — ruční spuštění

Tento postup použij, pokud chceš spouštět audit ručně, nebo jako referenci pro spouštěcího agenta. V čistém klonu ověř, že `origin` vede do `TSNheathen/ontos-analysis`. Příkazy spusť z kořene repozitáře. Do `issue_number` zadej kladné číslo umbrella issue bez znaku `#`.

```sh
printf 'Číslo umbrella issue: '
read -r issue_number
git fetch origin main &&
git switch --create "audit/issue-${issue_number}-$(date -u +%Y%m%d-%H%M%S)" FETCH_HEAD &&
cp templates/audit-specification.md audit-spec.md
```

V `audit-spec.md` vyplň **pouze povinné pole `AUDIT_ROOT`** kladným číslem, zápisem `#<číslo>` nebo úplnou URL issue v `TechsioCZ/ontos`. Zbývající pole můžeš ponechat prázdná. Celý strom, aktivní rozsah, potřebné kontrakty a ověření určí koordinátor. Nepřidávej tajné údaje.

V kořeni analytického klonu v novém terminálu vytvoř samostatný soukromý stav a socket. Profil připrav podporovaným způsobem své instalace, bez kopírování starých sessions. Cestu k privátnímu adresáři si uchovej pro případ technického obnovení stejného běhu.

```sh
umask 077
private_dir=$(mktemp -d "${TMPDIR:-/tmp}/ontos-audit.XXXXXXXX") || exit 1
export PRIME_AGENT_CODING_AGENT_DIR="$private_dir/state"
export PRIME_AGENT_DAEMON_SOCKET="$private_dir/daemon.sock"
./prime-agent.sh --version
./prime-agent.sh --help
```

Ověř podporu RLM, vstupu ze stdin a `--print`. Aktualizaci prováděj pouze při doložené potřebě a bezpečném postupu před spuštěním podle [P0](methodology/PROCESS.md). Ve stejném terminálu spusť celý audit.

```sh
./prime-agent.sh --print < initial-prompt.md
```

Po kontrole koordinátor automaticky publikuje zadání a výsledky do jediné vlastní větve. Poté ověří vzdálené SHA. Pokud zveřejnění selže nebo není bezpečné, vrátí lokální cestu a přesný důvod. Výsledky čti v `runs/<run_id>/report/index.html` offline nebo v `runs/<run_id>/findings.json`. Pracovní postup v produktu sestavuješ ručně.

## Orientace

- [Spouštěcí prompt](launch-prompt.md) — doporučený vstup pro vnějšího agenta.
- [Vstupní prompt Prime Agentu](initial-prompt.md) a [šablona zadání](templates/audit-specification.md).
- [Principy](methodology/PRINCIPLES.md) a [postup P0–P8](methodology/PROCESS.md)
- [Komunikace mezi moduly](methodology/INTEGRATION.md) a [ověření důkazů](methodology/EVIDENCE.md)
- [Výstupy, kontrola a publikace](methodology/REPORT.md)

Při cíleném opakování uveď odkaz na dřívější běh a důvod změny. Pro nový běh použij novou větev z aktuálního `main`. Více auditů sdílí důkazy pouze při výslovném zadání společné kampaně.
