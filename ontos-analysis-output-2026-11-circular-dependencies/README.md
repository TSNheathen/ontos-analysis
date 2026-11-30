# Audit #39 · analytický archiv

## Aktuální stav · `e204e628`

- [Aktualizace všech 20 issues](FINDINGS-UPDATE-e204e628.md) · [Registr nálezů](findings.json) · [Nové výsledky testů](runs/root39-delta-e204e628/tests.json)
- 39 historických nálezů zmapováno. SCC 8/12 přetrvávají, nesoulad CCC 10/11 potvrzen v izolované migraci. 9 cílených testů prošlo, ne plná akceptace.

## Historické běhy

- [Statický audit – HTML](runs/root39-20261126T162205Z-e8fe77fd/report/index.html) · [registr nálezů](runs/root39-20261126T162205Z-e8fe77fd/control/findings.json) · [grafy](runs/root39-20261126T162205Z-e8fe77fd/control/dependency-graph-index.json)
- [Ověření před opravou](runs/root39-pre-fix-20261126T165144Z-f0026e/report/summary.md) · [testy a logy](runs/root39-pre-fix-20261126T165144Z-f0026e/tests/test-log-index.json) · [matice 109 produktových případů](runs/root39-pre-fix-20261126T165144Z-f0026e/control/acceptance-validation-delta.json)
- [Vizuální přehled show-me](../ontos-analysis-show-me-2026-11-circular-dependencies/index.html)

Oba běhy používají [Ontos v připnuté revizi](https://github.com/TechsioCZ/ontos/tree/a6378d3a6ae6fe4cb6a555304a23b54c9c3bab65). Statická část pokrývá 20 úloh, 149 dílčích bodů a 123 případů včetně kontroly auditu. V navazujícím běhu prošlo 49 vybraných testů (39 jednotkových/kontraktových a 10 integračních s PostgreSQL). Z 109 produktových případů má 50 dílčí důkaz a 59 zůstává `NOT_RUN`; žádný nemá úplné akceptační `PASS`.

Archiv zachovává oba běhy a původní výsledky. V publikované kopii jsou odstraněny cesty konkrétního uživatele, cesty do dočasných sandboxů a identifikátory místních sessions; přehled úprav je v [manifestu](publication-manifest.json). Bare snapshot Ontosu, konfigurace harnessu a testovací pracovní kopie se nepřenášejí. Místo 21 surových logů jsou přiloženy sanitizované výpisy; manifest rozlišuje jejich původní a publikované kontrolní součty. Exchange spool je archiv, **nikoli** publikace do aktivního exchange kanálu ani potvrzení doručení.
