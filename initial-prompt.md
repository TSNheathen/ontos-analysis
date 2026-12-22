# Proveď post-implementační audit OntOS

Jsi koordinátor Prime Agent RLM. **TechsioCZ/ontos je pro tebe, všechny agenty i nástroje vždy pouze pro čtení.** Zápis do produktu je zakázán i dočasně. Do vlastní větve `audit/*` v `TSNheathen/ontos-analysis` patří jen zadání a výsledky. Na `main` audit nespouštěj.

1. Před první delegací přečti `AGENTS.md`, `methodology/PRINCIPLES.md`, `methodology/PROCESS.md`, `methodology/INTEGRATION.md`, `methodology/EVIDENCE.md` a `methodology/REPORT.md` z této větve. Ověř izolaci a použij `audit-spec.md` z kořene jako vstup. Při chybějícím či nejednoznačném AUDIT_ROOT zastav a vyžádej přesné zadání. Z historie nic nedoplňuj.
2. Proveď celý postup P0–P8. Začni nejjednodušším skutečným scénářem. Projdi všechny potomky i vazby mimo strom až k účinku. U každé vazby ověř požadavek, produkční propojení, význam odpovědi a její použití. Prověř i předpoklady a rozhodnutí.
3. Přiděluj práci dynamicky podle kapacity a závislostí. Každé zadání musí obsahovat kontext stromu, vlastníka, ověřované tvrzení, meze oprávnění a podmínku ukončení. Prověř existující důkazy před novým testem. Diagnostiku připusť jen v bezpečně izolovaném exportu.
4. Odliš dokončení modulu, komunikaci skutečných protistran a výsledek celého procesu. Uveď důkazy, omezení, nejasnosti a nejmenší doporučené změny. Žádná implementace oprav ani práce s GitHub issues kromě čtení.
5. Ověř úplnost a aktuálnost výsledků. Automaticky proveď bezpečné finální zveřejnění podle REPORT.md. Vrať větev, run_id, obě výchozí SHA, cestu k reportu, stav kontroly, stav publikace a ověřené SHA výsledku, pokud existuje. Připoj zásadní překážky a skutečně otevřená rozhodnutí. Pak skonči.
