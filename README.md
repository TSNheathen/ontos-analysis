# OntOS Analysis

Metodika pro kontrolu implementace po merge do `TechsioCZ/ontos/main`. Zadej jedno umbrella issue. Prime Agent projde celý jeho strom a přes hranice modulů ověří, zda běžný uživatel dosáhne požadovaného výsledku. Výstupem je mapa vazeb, doložené nálezy a návrhy minimálních oprav pro ruční zpracování.

**Všechny vzdálené repozitáře, včetně `TechsioCZ/ontos` a `TSNheathen/ontos-analysis`, jsou pro audit výhradně ke čtení.** Jediné povolené zápisy jsou lokální uvnitř skutečného adresáře `*/ontos-analysis/`. Žádný commit, push, vzdálená branch ani publikace. Platí pro všechny agenty, nástroje a podprocesy. Podrobnosti jsou v [AGENTS.md](AGENTS.md).

| Umístění | Obsah |
|---|---|
| `TSNheathen/ontos-analysis/main` | Metodika, spouštěcí i vstupní prompt, prázdné šablony a Prime Agent. |
| Lokální větev `audit/<run_id>` | Pouze výchozí revize metodiky; větev se nepublikuje ani na ní nevzniká auditní commit. |
| `ontos-analysis/output/<run_id>/` | Lokální zadání, kontrolní soubory, evidence, nálezy a offline report. Celá složka je ignorovaná Gitem. |
| `ontos-analysis/output/<run_id>/.private/` | Izolovaný stav, socket, dočasné soubory, exporty, diagnostika a surové logy běhu. |
| `ontos-analysis/.prime-agent/` | Ignorovaná lokální instalace a technické cache runtime. |

Historické větve s výsledky se neslučují do main. Případné přenesení lokálních výstupů řeší výhradně člověk mimo audit.

## Nový audit — doporučený postup

1. Otevři [spouštěcí prompt](launch-prompt.md) a zkopíruj celý jeho obsah.
2. V prvním řádku nahraď `#<číslo>` číslem umbrella issue v `TechsioCZ/ontos`. To je jediný povinný vstup.
3. Předej prompt agentovi, který má terminál, může spustit Prime Agent a má bezpečně omezená oprávnění podle následující sekce.

Spouštěcí agent sám připraví čistý klon, novou lokální větev `audit/issue-<číslo>-<UTC timestamp>` z aktuálního main a vlastní lokální adresář `output/<run_id>/`. Vyplní zadání, ověří instalaci, model a izolaci, spustí Prime Agent, vyčká na dokončení a ověří lokální výstupy. Children ani navazující moduly nemusíš vypisovat. Žádné výsledky neposílá na GitHub.

[Spouštěcí prompt](launch-prompt.md) je určen pro vnějšího agenta, který audit připravuje a spouští. [initial-prompt.md](initial-prompt.md) je vstup pro koordinátora Prime Agent RLM. Pokud spuštění není možné, agent uvede konkrétní překážku; nebude audit nahrazovat vlastní neřízenou analýzou.

## Výchozí model

**GPT 6.2 SOL — thinking high**, výhradně přes poskytovatele `openai-codex` (ChatGPT/Codex předplatné, OAuth). Očekávaný selektor je `openai-codex / gpt-6.2-sol`. Před každým během ověř skutečnou dostupnost přesného ID v autentizovaném katalogu tohoto poskytovatele a podporu high. Zabalený katalog neprokazuje, že nabízí GPT 6.2 SOL přímo přes Codex; samotný název v této dokumentaci dostupnost nezaručuje. Prime Inference nepoužívej ani jako náhradní poskytovatel.

[Launcher](prime-agent.sh) při zahájení print režimu příkazem `./prime-agent.sh --print` nebo `./prime-agent.sh -p` přidává výchozí výběr modelu a thinking. Explicitní kanonický příkaz auditu je uveden níže. RLM potomci standardně dědí model i úroveň thinking. Výchozí model a thinking neměň bez pokynu uživatele; poskytovatel musí zůstat `openai-codex`. Pokud přesný model chybí, uveď `MODEL_UNAVAILABLE`; pokud není doložená podpora high nebo runtime úroveň sníží, uveď `THINKING_UNSUPPORTED`. Nespouštěj audit pod jiným modelem ani nesnižuj reasoning potichu.

## Přihlášení — pouze ChatGPT/Codex OAuth

- Launcher při prvním použití nové izolované složky stavu vytvoří `settings.json` z [šablony](templates/prime-agent-settings.json). `onboardingShown: true` přeskočí úvodní onboarding Prime Intellectu a nastaví výchozího poskytovatele `openai-codex`. Šablona omezuje modely v daemonu na tohoto poskytovatele a vypíná telemetry i Agent Traces. Existující settings launcher nepřepisuje. Při starém nebo konfliktním profilu použij nový izolovaný stav; před interaktivním startem ověř, že účinné settings obsahují `onboardingShown: true`, `defaultProvider: openai-codex` a že žádné projektové settings nepřesměrují model na Prime.
- Agenti nikdy neotvírají Prime Intellect login, nevyužívají účet Prime, Prime API token, Prime Inference, jejich tým ani Prime Traces. Nepřebírej celé auth úložiště, settings ani sessions z předchozího běhu. Použij pouze platnou a bezpečně poskytnutou Codex OAuth autorizaci. Launcher nepředává ambientní `PRIME_API_KEY` ani `PRIME_TEAM_ID`. Poskytni pouze legitimní OAuth autorizaci OpenAI a potřebné read-only integrace; nepoužívej fallback poskytovatele.
- Je-li v izolovaném stavu dostupná platná OAuth autorizace `openai-codex` připravená podporovaným způsobem, není nutné další přihlášení. Jinak před auditem v interaktivním terminálu stejného izolovaného běhu otevři `./prime-agent.sh --provider openai-codex`, zadej `/login` a vyber výslovně **ChatGPT Plus/Pro (Codex Subscription)**, nikoliv první položku Prime Inference. Dokonči pouze oficiální OpenAI OAuth v prohlížeči a ukonči přihlašovací TUI, aniž bys spouštěl analýzu.
- Pokud OAuth potřebuje zásah uživatele, pozastav spuštění se stavem `AUTH_REQUIRED` a požádej pouze o autorizaci ChatGPT/Codex; neobcházej přihlášení. Nikdy nevypisuj tokeny ani neexportuj `auth.json`. Autentizace a případný lokální browser profil musí respektovat hranici zápisů v ontos-analysis. Pokud nelze OAuth nebo přeskočení onboardingu zajistit v dané instalaci, popiš překážku; nevracej se k Prime loginu.

## Před prvním použitím

- Použij čistý klon v adresáři s názvem `ontos-analysis`. Nepřebírej staré sessions ani změny jiné práce. Je-li potřebná soukromá záloha, ulož ji pouze uvnitř lokálního ontos-analysis, do ignorovaného prostoru.
- Launcher očekává lokální binárku `.prime-agent/bin/prime-agent`. Zdrojové kódy v [prime-agent/](prime-agent/) nejsou instalace. Zajisti kompatibilní lokální instalaci, bezpečný modelový profil a případnou aktualizaci pouze uvnitř ontos-analysis.
- Před zahájením použij prostředí, které technicky omezuje všechny zápisy na skutečný kořen ontos-analysis a vzdálené repozitáře výhradně na čtení. Pro produkt použij anonymní čtení, read-only integraci nebo bezpečný export. Agentům ani testům neposkytuj žádné oprávnění ke vzdálenému zápisu. Ověř izolaci i pro instalaci, Git, cache, testovací služby a všechny podprocesy. Nepoužívej symlinky nebo mounty vedoucí mimo povolený kořen k zápisu. Samotné instrukce, launcher a proměnné prostředí izolaci nevynucují.

## Alternativa — ruční spuštění

Tento postup použij, pokud chceš spouštět audit ručně, nebo jako referenci pro spouštěcího agenta. Nejdřív zajisti technickou izolaci podle předchozí sekce, ověř, že `origin` vede do `TSNheathen/ontos-analysis`, a že lokální klon je čistý a bez změn jiné práce. Příkazy spusť z jeho kořene.

```sh
umask 077
root=$(pwd -P)
[ "${root##*/}" = "ontos-analysis" ] || exit 1
[ -z "$(git status --porcelain)" ] || exit 1
printf 'Číslo umbrella issue: '
read -r issue_number
case "$issue_number" in
  ''|*[!0-9]*) exit 1 ;;
esac
[ "$issue_number" -gt 0 ] || exit 1
run_id="issue-${issue_number}-$(date -u +%Y%m%d-%H%M%S)"
git fetch origin main &&
git switch --create "audit/$run_id" FETCH_HEAD &&
[ ! -L output ] &&
mkdir -p output &&
mkdir "output/$run_id" &&
export ONTOS_AUDIT_DIR="$root/output/$run_id" &&
cp templates/audit-specification.md "$ONTOS_AUDIT_DIR/audit-spec.md" || exit 1
```

V `$ONTOS_AUDIT_DIR/audit-spec.md` vyplň **pouze povinné pole `AUDIT_ROOT`** kladným číslem, zápisem `#<číslo>` nebo úplnou URL issue v `TechsioCZ/ontos`. Zbývající pole můžeš ponechat prázdná. Celý strom, aktivní rozsah, potřebné kontrakty a ověření určí koordinátor. Nepřidávej tajné údaje.

V tomtéž izolovaném shellu vytvoř samostatný soukromý stav a socket, dočasné adresáře a lokální domov pro podprocesy. Nekopíruj předchozí sessions. Launcher inicializuje nový stav pomocí šablony s přeskočením onboardingu. Připrav pouze OAuth autorizaci OpenAI podle sekce výše; nenastavuj přístup ke vzdálenému zápisu.

```sh
private_dir="$ONTOS_AUDIT_DIR/.private"
mkdir "$private_dir" &&
mkdir "$private_dir/tmp" "$private_dir/home" "$private_dir/config" "$private_dir/xdg-state" &&
export TMPDIR="$private_dir/tmp" &&
export HOME="$private_dir/home" &&
export XDG_CONFIG_HOME="$private_dir/config" &&
export XDG_STATE_HOME="$private_dir/xdg-state" &&
export PRIME_AGENT_CODING_AGENT_DIR="$private_dir/state" &&
export PRIME_AGENT_DAEMON_SOCKET="$private_dir/daemon.sock" || exit 1
```

Po přípravě OAuth profilu ověř verzi, nápovědu, RLM, stdin, `--print`, `--provider`, `--model` a `--thinking`. Ověř v aktuálním katalogu přesný řádek provider `openai-codex`, model `gpt-6.2-sol` a podporu reasoning; nepovažuj pouhý návratový kód seznamu modelů za důkaz dostupnosti. Podporu high ověř v dostupných modelových metadatech, protože sloupec thinking sám o sobě neprokazuje konkrétní úroveň. Jestliže je cesta k unix socketu příliš dlouhá, použij kratší cestu ke klonu ontos-analysis, nikoli socket mimo něj.

```sh
./prime-agent.sh --version
./prime-agent.sh --help
./prime-agent.sh model list gpt-6.2-sol
```

Aktualizaci prováděj pouze při doložené potřebě a bezpečném postupu před spuštěním podle [P0](methodology/PROCESS.md). Pokud je model dostupný a high podporováno, ve stejném shellu spusť:

```sh
./prime-agent.sh --provider openai-codex --model gpt-6.2-sol --thinking high --print < initial-prompt.md
```

Koordinátor ověří skutečný model a thinking, zpracuje audit a ponechá výsledky výhradně na disku. Ověř, že nedošlo k žádnému commitu, vzdálenému zápisu ani změně verzovaných souborů. Report otevři offline jako `output/<run_id>/report/index.html`, strojově čitelný výstup je `output/<run_id>/findings.json`. Agent vrátí jejich absolutní lokální cesty a stav dokončení. Pracovní postup v produktu sestavuješ ručně.

## Orientace

- [Spouštěcí prompt](launch-prompt.md) — doporučený vstup pro vnějšího agenta.
- [Vstupní prompt Prime Agentu](initial-prompt.md) a [šablona zadání](templates/audit-specification.md).
- [Principy](methodology/PRINCIPLES.md) a [postup P0–P8](methodology/PROCESS.md)
- [Komunikace mezi moduly](methodology/INTEGRATION.md) a [ověření důkazů](methodology/EVIDENCE.md)
- [Lokální výstupy a kontrola](methodology/REPORT.md)

Při cíleném opakování uveď odkaz na dřívější běh a důvod změny. Pro nový běh použij novou lokální větev z aktuálního main a nový adresář output. Více auditů sdílí důkazy pouze při výslovném zadání společné kampaně a pouze lokálně uvnitř ontos-analysis.
