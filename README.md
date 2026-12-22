# OntOS Analysis

Metodika pro kontrolu implementace po merge do `TechsioCZ/ontos/main`. Zadej jedno umbrella issue. Prime Agent projde celý jeho strom a přes hranice modulů ověří, zda běžný uživatel dosáhne požadovaného výsledku. Výstupem je mapa vazeb, doložené nálezy a návrhy minimálních oprav pro ruční zpracování.

**Všichni agenti mají k `TechsioCZ/ontos` výhradně čtecí přístup.** Platí i pro lokální checkout, GitHub objekty a všechny spuštěné nástroje. Audit nikdy nezakládá issues. Podrobnosti jsou v [AGENTS.md](AGENTS.md).

| Umístění | Obsah |
|---|---|
| `TSNheathen/ontos-analysis/main` | Metodika, vstupní prompt, prázdné šablony a Prime Agent. |
| Vlastní větev `audit/<název>` | Soubor `audit-spec.md` a očištěné výsledky v `runs/<run_id>/`. |
| Soukromé prostředí operátora | Instalace, přihlašovací údaje, relace, socket, pracovní kopie a surové logy. |

Větve s výsledky se neslučují do `main`. Vylepšení metodiky přenášej samostatně bez dat běhu.

## Před prvním použitím

- Použij čistý klon analytického repozitáře. Před aktualizací starého klonu si případné potřebné relace soukromě zazálohuj mimo pracovní strom. Starší revize je verzovaly. Nikdy automaticky neobnovuj jejich cíle.
- [Launcher](prime-agent.sh) očekává lokální binárku `.prime-agent/bin/prime-agent`. Zdrojové kódy v [prime-agent/](prime-agent/) nejsou instalace. Zajisti kompatibilní lokální instalaci a profil bez přístupu pro zápis do produktu.
- Omez práva na úrovni prostředí. Pro produkt použij anonymní čtení, read-only integraci nebo bezpečný export. Pro závěrečnou publikaci poskytni koordinátorovi oddělené oprávnění pouze k `TSNheathen/ontos-analysis`. Testy a pracovníci ho nesmějí získat. Samotný prompt ani launcher oprávnění neodebírají.

## Nový audit

V čistém klonu ověř, že `origin` vede do `TSNheathen/ontos-analysis`. Zvol nový název větve. Příkazy spusť z kořene repozitáře.

```sh
git fetch origin main &&
git switch --create "audit/$(date -u +%Y%m%d-%H%M%S)" FETCH_HEAD &&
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

- [Vstupní prompt](initial-prompt.md) a [šablona zadání](templates/audit-specification.md)
- [Principy](methodology/PRINCIPLES.md) a [postup P0–P8](methodology/PROCESS.md)
- [Komunikace mezi moduly](methodology/INTEGRATION.md) a [ověření důkazů](methodology/EVIDENCE.md)
- [Výstupy, kontrola a publikace](methodology/REPORT.md)

Při cíleném opakování uveď odkaz na dřívější běh a důvod změny. Pro nový běh použij novou větev z aktuálního `main`. Více auditů sdílí důkazy pouze při výslovném zadání společné kampaně.
