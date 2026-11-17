# OntOS — Audit C → D: aktuální vstupní zadání

**Policy version:** `2026-11-17-dev-preflight-v1`.
**Workspace:** `TechsioCZ/ontos-analysis`, větev `audit/2026-11-c-to-d-e2e`.
**Předmět:** aktuální připnutý vzdálený `TechsioCZ/ontos/main`.
**Řídicí root:** https://github.com/TechsioCZ/ontos-analysis/issues/1
**Závazný PO dodatek:** https://github.com/TechsioCZ/ontos-analysis/issues/1#issuecomment-6954335915
**Produktová C17 změna scope:** https://github.com/TechsioCZ/ontos/issues/1159#issuecomment-6954463724

## Povinné čtení a přesná autorita

Před jakoukoli delegací přečti tento soubor **a celý zachovaný metodický podklad** [audit-reference/initial-prompt-2026-11-12.md](audit-reference/initial-prompt-2026-11-12.md). Podklad je byte-identická kopie dosavadního listopadového zadání (Git blob `00ec0a5fe841b87eefb9c4724a2dcefadb49d8e1`); žádné detailní E2E, evidence, source, report nebo stop pravidlo se jeho přesunem neztrácí. Nejde o pokyn pokračovat v říjnové session. Všechny cesty uváděné v podkladu jsou nadále vztažené ke kořeni workspace.

Dále přečti root #1 včetně PO dodatku a relevantní child zadání. Tento soubor a explicitní PO dodatek **supersedují jen**: (a) starý auditní memory resume; (b) absolutní zákaz aktualizace harnessu/dependencies v přípravné fázi; (c) nesprávné použití `ontos-analysis/main` místo skutečného auditního HEAD; (d) C17/PayKit DEV closure versus manuální produktová acceptance. Ostatní schválené business normy, bezpečnost, metodika i omezení zůstávají. Nepoužívej obecné „nejnovější text vždy vyhrává“.

Do každého assignmentu předej tyto účinné výjimky i zachované limity; nestačí odkaz, který worker nepřečetl. Ulož hash obou zadání a snapshot PO rozhodnutí. Nečti skutečné `.env`, nevypisuj secrets.

## 1. Žádný říjnový resume

Aktivní paměť `ontos-audit-completed-artifacts` a její refinement/resume instrukce byly z verzované `.prime-agent/state/sessions/harness/harness_state.json` odstraněny na výslovný pokyn PO. Starý obsah zůstává v Git historii; říjnový `ontos-analysis-output/` se nesmí přepisovat.

Lokální agent zkontroluje skutečně načítaný store. Pokud v lokální kopii zůstává tentýž starý auditní záznam, po soukromé záloze odstraní **jen tento záznam a jeho navázané resume instrukce**, ne ostatní konfiguraci nebo paměť. Neattachuje říjnovou session, nepoužije `--resume` říjnového runu, neobnoví `continuation-6`, starý SHA nebo mezistav 49 nálezů. Žádný starý goal/heartbeat/schedule nesmí audit sám obnovit. Cizí sessions a schedules neovlivňuj.

Jeden nový listopadový run má vlastní run_id, manifest a ledger. Resume je povolen pouze pro skutečně kompatibilní **nový listopadový run**, po kontrole identity a checkpointu, aby nevznikl druhý paralelní audit.

## 2. Automatická údržba harnessu před freeze — CD-01 / #2

**Odpovídá lokální koordinující agent na zařízení operátora.** Toto je nová úzká write autorizace PO pro lokální runtime, nikoli oprávnění měnit produkt nebo psát patche do Prime Agentu.

1. Ověřit lokální launcher/install/store cesty, verzi binárky, podporované CLI, channel/pin a aktivní sessions; respektovat pracovní změny. Verzované zdroje nejsou důkazem nainstalované verze.
2. Vytvořit obnovitelnou **soukromou lokální** zálohu nastavení a potřebného state/instalace. Obsah auth/secrets nesmí do Git, reportu ani modelového kontextu. Zachovat model/provider nastavení, autentizaci, MCP, profily, vlastní skills/prompty, wrapper, cesty, proxy/CA a nesouvisející data. Ve veřejné evidenci jen bezpečné ID zálohy a výsledek kontroly zachování.
3. Automaticky použít podporovaný oficiální updater v projektovém prefixu, typicky `./prime-agent.sh update`, **až skutečná lokální verze/help a kontrola vedlejších účinků potvrdí podporu**. Aktualizovat na nejnovější kompatibilní vydání v povoleném kanálu; nerušit explicitní pin ani nepřecházet svévolně na beta. Žádné `--force`, reset konfigurace, globální uninstall nebo slepé `curl | sh`.
4. Updater může zastavit daemon. Údržba proto musí být bezpečná launcher/supervisor fáze před auditními workery; nikdy nezastavit cizí session/daemon ani provádět nekontrolovaný self-restart. Pokud updater bezpečnou izolaci neumí, zapsat UPDATE_BLOCKED místo improvizace. Ověřený zdrojový podklad: `prime-agent/README.md` a `prime-agent/install-rust.sh`; není to záruka chování jiné lokální verze.
5. Aktualizovat/synchronizovat **dependencies harnessu** podporovaným installerem/release-specific lockovaným bootstrapem ve stejné projektové instalaci/venv. Žádné neomezené `pip -U`/`npm -g` ani ruční změny zdrojového harnessu.
6. Ověřit binárku/runtime dependencies a zachování lokálního nastavení, zapsat před/po verze, release/hash, podporované příkazy a exit codes do `control/harness-maintenance.json`. Při selhání jednou bezpečně obnovit zálohu nebo zastavit aktivaci s blockerem. Neprovádět nekonečné reinstalace. Po freeze už updater neběží.

**Dependencies OntOS jsou jiná věc:** připravit toolchain z připnutého `.mise.toml`/manifestu a instalované dependencies synchronizovat z jeho lockfile (podporovaný postup `mise exec -- pnpm install --frozen-lockfile` v `app/`, po kontrole aktuálního guidance). Žádné `pnpm update`, změny package/lockfile, framework upgrady nebo bypass hooks. Zachovat tracked source beze změn; používat izolovaný dočasný testovací prostor.

## 3. Lokální preflight a správný baseline

Vzdálená revize podkladů není lokální preflight. **LOCAL_PREFLIGHT zůstává NOT_RUN**, dokud agent na zařízení nedoloží skutečné kroky podle aktualizovaného https://github.com/TechsioCZ/ontos-analysis/issues/2 a https://github.com/TechsioCZ/ontos-analysis/issues/3 .

Po údržbě zaznamenat:
- aktuální `product_main_sha`;
- `analysis_branch` a **`analysis_working_sha` skutečně použité auditní větve**;
- hash tohoto entrypointu, zachovaného metodického podkladu a snapshot autorit včetně komentářů;
- harness binary/release, toolchain, dependency lock fingerprint, bezpečné environment IDs a čas.

`ontos-analysis/main` je jen volitelný vedlejší údaj, nikdy náhrada auditního HEAD. Během jednoho runu SHA tiše neměň. Změna vstupů vyžaduje cílenou impact analýzu a nový delta baseline.

#2 vlastní safe update, čistou session, source/merge inventory, 8 root maps a konečné workstreamy. #3 vlastní skutečnou lokální environment readiness a detailní matici: DB/SpiceDB, účinné migrace/role, potřebné owner/Shell buildy, browser a bezpečnost testů. Žádné čtení secrets; žádný produkční DB reset, live efekt nebo cloud provisioning. Nenahrazovat testované auth/owner/persistence hranice fake jen kvůli zelenému testu. Bezpečný existující init/migrace pouze na určené zahoditelné DB.

## 4. Konkrétní acceptance matice a chybějící údaje

Kontrola podkladů a doplněné gaps jsou přímo v #3. Normy pro 8 rootů a mapa 60 ID / 59 ownerů jsou dostupné; **run-specific matice dosud neexistuje** a nesmí být předstírána pouhým task-indexem.

Před přiřazením každé doménové dávky doplnit case ID, source/requirement/ONT-AUD refs, Given/When/Then, přesný existující test/path/name/filter/command, očekávaný business výsledek a assertions, real/fixture hranice, baseline/test/build SHA, prostředí, vlastníka/dependencies, evidence level, výsledek/původ důkazu a stop/resume trigger. Chybějící data přidat do `control/acceptance-gaps.json` s ownerem, ne do nových GitHub issues. Nevymýšlet očekávání, nepsat v auditu nové produktové testy. Manuální credentials nejsou veřejná pole matice.

Použít konečné namespaces C14, C15, C16, C17-DEV, C18, PARTY, MV a vazby na ONT-AUD-0001..0060. /0002 a /0003 samostatně v #1226, /0006 v #1196. Jeden case může pokrýt více ID; každé ID má vlastní disposition. Detailní cases uzamyká #3 po #2; nevytvářet kruhovou dependency, že #2 musí mít matici dřív než #3.

## 5. C17 / PayKit — přijaté DEV testování a PASS

PO 17. 11. výslovně přijal testování adoptnutého PayKitu/C17 jako hotové pro **DEV prostředí**. Manuální produktovou acceptance si zajistí sám/tým. Její absence **není podmínkou DEV PASS, auditního předání, DONE_READY v DEV scope ani následného Done**.

- Skutečně vykonaný zelený test = **PASS**, v pravdivém levelu/hranici a se skutečným původem/SHA. UNIT/CONTRACT/INTEGRATION/E2E_NATIVE/E2E_PROVIDER_SANDBOX se nepřejmenovávají, ale PASS se nesnižuje kvůli širší netestované produktové hranici.
- PO přijetí scope evidovat samostatně jako `dev_acceptance_disposition: ACCEPTED_BY_PO`. Není to vymyšlený nový test run; skipped/NOT_RUN ani FAIL nejsou nový PASS. Nově doloženou vadu nezamlčet.
- Převzaté skutečné zelené výsledky zachovat jako PASS, označit zdroj a to, že nejde o vlastní reprodukci. PR #1479 uvádí Stripe 11/11 a GoPay 8/8; staré NOT RUN v acceptance README patří jeho lane, nikoli automaticky všem pozdějším běhům. Neopakovat přijaté výsledky jen kvůli nesjednocenému prose reportu nebo širšímu product sign-off.
- Původní absolutní povinnost kompletní externí sandbox/product conformance **se ruší jako DEV closure gate C17**. Bezpečné sandboxy jsou nadále povolené, ale nové běhy pouze podle konečného zadání/delta potřeby, ne jako automatická další kampaň.
- Reálný PSP ingress přes celý Shell/Core/Payment, širší produktové journey, Comgate definitive refund proof z produkčních statements a live/cutover předat odděleně jako `MANUAL_PRODUCT_ACCEPTANCE`, `required_for_dev_closure: false`. Jejich absence sama neblokuje DEV výsledek. Agent nikdy neprovádí skutečné platby/refundy.
- Test očekávaného `REFUND_PENDING`, `UNSUPPORTED` nebo odmítnutí může správně projít. PASS testu neznamená skutečné `REFUND_CONFIRMED` nebo podporu jiné operace.

Výjimka se vztahuje pouze na C17/PayKit a jeho DEV closure; nemění C16 owner/security/money kontrakty a nedává C14 ani ostatním rootům automatický PASS. Funkční nálezy a povinné acceptance ostatních oblastí se posuzují podle jejich skutečného scope.

## 6. Zachované pevné hranice a provedení

Osm rootů: ontos#1096, #335, #1145, #1146, #1160, #1215, #1094, #1322. Pracovní strom zůstává #2–#11; žádné další issues/children bez nového PO zadání. FX #344 zůstává later; PARK/LATER ani budoucí D/E/F/G neaktivovat. Žádné agentní Zerops/Cloudflare testování/deployment, lidské demo není gate. Žádné automatické GitHub mutace, product fixes, commit/push/merge/rollout auditních workerů. Úpravy tohoto zadání byly zvlášť povoleny PO; nejsou trvalým oprávněním workerů.

Výstupy pouze `ontos-analysis-output-2026-11-c-to-d/runs/<run_id>/`; starý říjnový output read-only. Jeden koordinátor, nejvýše 4 subagenti včetně reviewerů, žádná worker→worker delegace. Jeden primární průchod, jedno nezávislé review kritických claims, nejvýše jedno cílené doplnění a jeden technický resume; dva pokusy bez nového důkazu → stop. BLOCKED se sám nevrací do fronty. Jeden finální report, žádné review reviewera. Limity nezakrývají FAIL ani skutečnou vadu.

`SEALED` = dokončené vyhodnocení, ne automatický PASS. Report vrátí 8 scoped verdictů a 60 dispositions; C17 uvede DEV scope a oddělený manuální product handoff. Předepsané relevantní post-merge ověření ostatních scopes zůstává. Skutečné uzavření issues je samostatná autorizovaná akce.

## První vykonatelný krok

Na lokálním zařízení provést **jen CD-01/#2 a navazující CD-02/#3 přípravu**, včetně bezpečné automatické údržby výše, skutečného preflightu a doplnění matice. Poté předat readiness/blockers a zastavit. Bez samostatného zadání nespouštět doménové E2E či celý audit. Publikace těchto instrukcí sama žádný updater, daemon, test nebo nový run nespouští.
