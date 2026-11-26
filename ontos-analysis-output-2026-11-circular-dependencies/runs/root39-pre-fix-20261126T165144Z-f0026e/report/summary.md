# Audit #39 – ověření před opravou

Revize `a6378d3a6ae6fe4cb6a555304a23b54c9c3bab65` · běh `root39-pre-fix-20261126T165144Z-f0026e`. Původní statický report je beze změny.

## Výsledek

- Spuštěno **49 existujících testů**: 39 jednotkových nebo kontraktových, 10 integračních se skutečným izolovaným PostgreSQL. Všech 49 prošlo ve vlastním rozsahu.
- Akceptační matice: **50 ze 109 produktových případů má dílčí důkaz, 59 zůstává NOT_RUN**. Žádný případ tím není jako celek prohlášen za PASS. Některé testy sdílejí stejnou dílčí aserci; běžely jednou.
- Plné migrace `pnpm run db:migrate` proběhly na prázdném PostgreSQL 18.6; kontrola ověřila čtyři oddělené runtime role bez superuser a BYPASSRLS. Skutečná aplikační cesta se SpiceDB nebo demo neproběhla. U integračních testů je nutné respektovat substituované transporty a fixture identity.

## Co to znamená pro opravy

1. **#99 – CCC reconciliation:** na čistě zmigrovaném PostgreSQL pozorovací a uzavírací rutina stále očekávají 11 kategorií a odkazují na `CURRENCY_PREFERENCE`. Tabulkový CHECK ji už nepovoluje a její verifier chybí. Jde o potvrzený nesoulad instalovaného schématu v sandboxu, nikoli o prokázaný produkční incident nebo o běh celé reconciliation cesty. Priorita: sladit katalog/rutiny a ověřit novou i migrovanou DB bez porušení historie.
2. **#97 – sdílený worker host:** existující test potvrzuje ukončení sousedních smyček při neodchycené chybě a samostatný test potvrzuje další tick po typované chybě. PostgreSQL test ověřuje samostatné claimy v normálním běhu, ne nepřetržitý pokrok při fatálním selhání souseda. Priorita: otestovat požadovanou izolaci po opravě.
3. **#98 – řízené dokončení práce:** PostgreSQL testy ověřily, že nevyřízená práce blokuje seal a že přijatá práce v Order fixture může skončit a uvolnit přechod. Nejde o plné ověření aplikační cesty Privacy/Shell/SpiceDB.

## Důkazy a mezery

- [Výpis testů, příkazy, úrovně a logy](../tests/test-log-index.json)
- [Matice případů a jejich zbývající mezery](../control/acceptance-validation-delta.json)
- [Read-only katalog PostgreSQL pro #99](../tests/ccc-migrated-contract-detail.log)

Testy běžely výhradně v oddělené kopii ze snapshotu, bez externího spojení nebo pouze na loopbacku odděleného PostgreSQL. Node 26.13.1 byl ověřen proti distribučnímu checksumu, pnpm byl 12.16.1. Příprava závislostí použila veřejný registr pouze ke stažení, bez spuštění lifecycle skriptů. Nebyl ověřován živý systém ani reprodukována zranitelnost. Ontos ani GitHub nebyly změněny.
