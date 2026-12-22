AUDIT_ROOT = #<číslo>

Spusť kompletní postimplementační audit umbrella issue AUDIT_ROOT
v repozitáři TechsioCZ/ontos, včetně všech jeho children.

Pro realizaci použij aktuální metodiku z repozitáře
TSNheathen/ontos-analysis/main.

Samostatně proveď následující:

1. Dohledání a přípravu aktuálního repozitáře ontos-analysis.
   Ověř origin, použij čistý lokální klon ve složce ontos-analysis
   a nepřebírej ani neresetuj cizí práci.
2. Seznámení s README.md, AGENTS.md a aktuálním postupem auditu
   z nejnovějšího main. Pro technické kroky použij ruční postup
   v README jako referenci.
3. Vytvoření nové výhradně lokální auditní branche z nejnovějšího main.
   Název branche odvoď z čísla umbrella issue a UTC timestampu
   ve formátu audit/issue-<číslo>-<YYYYMMDD-HHMMSS>.
4. Vytvoření nového výhradně lokálního adresáře output/<run_id>/
   uvnitř ontos-analysis. Použij run_id shodné s názvem branche bez audit/.
   Do něj zkopíruj audit-spec.md z aktuální šablony a vyplň AUDIT_ROOT.
   Ostatní pole ponech prázdná. Absolutní cestu k němu předej jako
   ONTOS_AUDIT_DIR podle README.
5. Přípravu izolovaného prostředí pro nový audit bez použití
   předchozích sessions. Stav, socket, dočasné soubory, diagnostiku
   a surové logy ulož do output/<run_id>/.private/ uvnitř ontos-analysis.
   Nastav prostředí podle README ještě před jakýmkoli spuštěním runtime.
6. Ověření instalace a kompatibility Prime Agentu v novém prostředí.
   Launcher inicializuje settings z aktuální šablony
   (onboardingShown: true). Přeskoč Prime Intellect onboarding
   a nikdy neprováděj jejich login. Výchozí model je GPT 6.2 SOL
   s thinking high výhradně přes ChatGPT/Codex předplatné (openai-codex, OAuth).
   Použij jen platnou OpenAI Codex OAuth autorizaci. Pokud chybí,
   použij výhradně /login → ChatGPT Plus/Pro (Codex Subscription)
   podle README. Vyžaduje-li autorizace zásah uživatele, pozastav
   spuštění s AUTH_REQUIRED. Neobcházej OAuth a nevyužívej Prime účet.
   Ověř dostupnost přesného modelu a high přímo u openai-codex podle README.
   Žádný fallback na jiného poskytovatele. Aktualizaci prováděj pouze
   v případě doložené potřeby a podle P0, uvnitř ontos-analysis.
7. Skutečné spuštění Prime Agentu s využitím aktuálního initial-prompt.md
   a RLM metodiky podle instrukcí repozitáře.
8. Vyčkání na dokončení auditu a ověření lokálních výsledků
   v output/<run_id>/. Žádný commit, push ani vzdálená větev.

ZÁVAZNÁ PRAVIDLA:

- TechsioCZ/ontos je striktně READ-ONLY pro všechny agenty
  i jimi spouštěné nástroje. Před spuštěním ověř technické omezení
  oprávnění bez pokusného zápisu. Ověř je i pro podprocesy.
- Veškeré zápisy jsou povoleny výhradně lokálně uvnitř skutečného
  adresáře */ontos-analysis/. Výstupy patří pouze do output/<run_id>/.
  Platí i pro všechny nástroje a podprocesy, cache, testy a dočasná data.
  Vynucuj hranici filesystemu; nepiš do /tmp ani mimo tento kořen.
- Veškeré vzdálené repozitáře a GitHub integrace jsou READ-ONLY,
  včetně TSNheathen/ontos-analysis. Žádné commity, pushe, publikace
  ani vzdálené branche. Nikomu neposkytuj oprávnění ke vzdálenému zápisu.
- Neupravuj main ani metodiku auditu. Nezakládej GitHub issues ani PR.
- Nepoužívej výsledky předchozích auditů jako výchozí kontext.
- Neprováděj audit samostatně místo Prime Agentu.
- Prime Intellect/Prime Inference jsou zakázáni jako poskytovatelé
  modelů i pro subagenty, záložní modely a pomocné úlohy. Nevyžaduj
  Prime přihlášení, tým, API klíč či Prime Traces.
- Nedotazuj se na informace, které lze samostatně dohledat.
- Pokud nelze splnit bezpečnostní nebo technické předpoklady,
  zastav se a vypiš konkrétní překážku.

Po dokončení mi poskytni název lokální auditní branche,
absolutní lokální cestu k reportu a findings.json, skutečný použitý
model a thinking, stav dokončení auditu a případné překážky.
Výsledky zůstanou pouze lokální; nepublikuj je.
Nepovažuj pouhé spuštění procesu za dokončený audit.
