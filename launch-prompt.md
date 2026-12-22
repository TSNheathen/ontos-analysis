AUDIT_ROOT = #<číslo>

Spusť kompletní postimplementační audit umbrella issue AUDIT_ROOT
v repozitáři TechsioCZ/ontos, včetně všech jeho children.

Pro realizaci použij aktuální metodiku z repozitáře
TSNheathen/ontos-analysis/main.

Samostatně proveď následující:

1. Dohledání a přípravu aktuálního repozitáře ontos-analysis.
   Ověř origin, použij čistý klon a nepřebírej ani neresetuj cizí práci.
2. Seznámení s README.md, AGENTS.md a aktuálním postupem auditu
   z nejnovějšího main. Pro technické kroky použij ruční postup
   v README jako referenci.
3. Vytvoření nové auditní branche z nejnovějšího main.
   Název branche odvoď z čísla umbrella issue a UTC timestampu
   ve formátu audit/issue-<číslo>-<YYYYMMDD-HHMMSS>.
4. Vytvoření audit-spec.md z aktuální šablony a vyplnění AUDIT_ROOT.
   Ostatní pole ponech prázdná.
5. Ověření instalace a kompatibility Prime Agentu.
   Aktualizaci prováděj pouze v případě doložené potřeby a podle P0.
6. Přípravu izolovaného prostředí pro nový audit bez použití
   předchozích sessions.
7. Skutečné spuštění Prime Agentu s využitím aktuálního initial-prompt.md
   a RLM metodiky podle instrukcí repozitáře.
8. Vyčkání na dokončení auditu a ověření publikace výsledků
   do vlastní auditní branche.

ZÁVAZNÁ PRAVIDLA:

- TechsioCZ/ontos je striktně READ-ONLY pro všechny agenty
  i jimi spouštěné nástroje. Před spuštěním ověř technické omezení
  oprávnění bez pokusného zápisu. Ověř je i pro podprocesy.
- Zápis výsledků je povolen pouze koordinátorovi a pouze
  do vlastní auditní branche v TSNheathen/ontos-analysis.
- Neupravuj main ani metodiku auditu. Nezakládej GitHub issues ani PR.
- Nepoužívej výsledky předchozích auditů jako výchozí kontext.
- Neprováděj audit samostatně místo Prime Agentu.
- Nedotazuj se na informace, které lze samostatně dohledat.
- Pokud nelze splnit bezpečnostní nebo technické předpoklady,
  zastav se a vypiš konkrétní překážku.

Po dokončení mi poskytni odkaz na auditní branch,
umístění výsledného reportu a stav dokončení auditu.
Pokud publikace neproběhla, uveď dostupnou lokální cestu a přesný důvod.
Nepovažuj pouhé spuštění procesu za dokončený audit.
