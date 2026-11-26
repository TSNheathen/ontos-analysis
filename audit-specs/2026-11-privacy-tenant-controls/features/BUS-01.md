<!-- ontos-privacy-tenant-controls:2026-11:BUS-01 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

**Parent:** [ROOT #12](https://github.com/TechsioCZ/ontos-analysis/issues/12)
**Pracovní větev:** [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls)
**Proces:** [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md)
**Stav auditního běhu:** NOT_STARTED. **Stav všech acceptance scénářů:** NOT_RUN.
**Evidence:** níže uvedené source reference jsou podklady ke specifikaci; nejsou výsledky E2E. Výsledky a odkazy na runtime důkazy se zapisují odděleně do evidence registry v task output adresáři.

## Závazné směrování repozitářů

- **WORKING / OUTPUT:** TechsioCZ/ontos-analysis v pracovní branch určené umbrella a CTRL-01.
- **SOURCE:** TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33 jako kontrolní baseline; aktuální read-only snapshot a přesný mount určí CTRL-01. Ontos kód, konfiguraci, issues ani PR neměnit.
- **Výstupy:** `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/BUS-01/`; čitelný report.md a evidence registry patří do tohoto adresáře.
- Kvalifikované source cesty níže nepatří do working repa. Absence app/ v ontos-analysis není chybějící produktová implementace; chybějící SOURCE přístup je přístupová blokace.
- Tvrdý předpoklad je CTRL-01. CORE-02, ARCH-01 a CORE-01 předávají neblokující handoffy; nezávislou analýzu lze zahájit bez čekání na jejich dokončení.

## Cíl, rozsah a stav rozhodnutí

Zjistit, kde aplikace oprávněně vyžaduje business schválení nákupu či obchodní/finanční výjimky a kde by stejný intent mohl navíc procházet generickým Core command approval. Výsledkem musí být konkrétní call-chain a počet skutečných lidských rozhodnutí, ne závěr odvozený jen z názvu Action nebo presence approve mode.

Práce je analytická. Návrhy tenant defaultů, tolerancí a self-approval nejsou schválené PO změny. Nesmí se aktivovat PARK Purchasing Approval ani další roadmap scope. Přítomnost kódu, registrace capability, aktivace modulu a dostupnost runtime workflow jsou samostatná fakta. Finanční a obchodní operace zahrnout pouze podle skutečně nalezeného owner inventáře; nevytvářet předpoklad, že platební či účetní runtime už existuje.

## Evidence registry a doložená fakta

Kontrolní čtení proběhlo proti main 252697d09f4182e38005a2d9d6d722ae3f2e4c33. Cesty jsou SOURCE locators, ne soubory pracovního repozitáře.

| ID | Zdroj | Doložený kontrakt |
|---|---|---|
| E1 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/shared/domain/purchasing-approval.ts`; ApprovalHierarchySchema, applyApprovalDecision, revalidateApproval | 1–20 úrovní; každá ONE_APPROVER; selfApprovalPolicy DENY/ALLOW; proposal i route mají vlastní identity a currentness. |
| E2 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/shared/domain/purchase-limit-policy.ts`; resolveEffectivePurchaseLimitPolicy | MONETARY_LIMIT/UNLIMITED, explicitní default/override; absence je NO_EFFECTIVE_POLICY. |
| E3 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/shared/domain/purchase-limit-evaluation.ts` | WITHIN_LIMIT versus APPROVAL_REQUIRED; přesná měna, hodnoty a source revisions. |
| E4 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/src/actions/decide-purchase-approval-request.action.ts` | modes jsou run/propose bez generic approve; actor se bere z trusted scope, ne z payloadu. |
| E5 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/src/actions/revalidate-order-purchase-approval.action.ts`; `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/src/services/order-approval-finalization.service.ts` | Revalidation/finalization má owner-mediated kontrakt pro commerce-order a identity subject; nestačí pouze číst deklarovaný approve mode. |
| E6 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/src/access/approvals/approval.ts`; ApprovalPolicy, approve | Core rozlišuje permitted/forbidden self-approval; identity-bound command nelze takto approve; zvýšení authority vyžaduje jiného approvera. |
| E7 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/apps/shell-super-app/api/access-admin/approvals-live.ts` | Shell command approval zde předává selfApproval forbidden; není to automatický důkaz přepsání každé business policy. |
| E8 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/src/policies/purchasing-approval.policy.ts` | Purchasing Approval policy je owner-local; vstupem je aktuální approval-required proposal bez reservation/payment side effects. |

[Purchasing Limits #263](https://github.com/TechsioCZ/ontos/issues/263) výslovně odlišuje limit samostatné nákupní autority od budgetu, credit exposure a tvrdého finančního maxima. Při čtení měly [#317](https://github.com/TechsioCZ/ontos/issues/317), [#320](https://github.com/TechsioCZ/ontos/issues/320), [#321](https://github.com/TechsioCZ/ontos/issues/321) a [#322](https://github.com/TechsioCZ/ontos/issues/322) execution PARK pro roadmap krok 32. Ověřit aktuální stav; toto issue jej nemění. [#1219](https://github.com/TechsioCZ/ontos/issues/1219) a [#1246](https://github.com/TechsioCZ/ontos/issues/1246) jsou existující auditní/patch reference, nikoliv důkaz stále přítomné vady.

**Dosud neprokázané hypotézy:** stejný nákup potřebuje druhé Core lidské approval; Shell zákaz self-approval se uplatní i na CCC ALLOW cestu; finanční prahy jsou centralizované. Tyto hypotézy musí projít trace a nativním ověřením. Dvacet povolených úrovní není povinných dvacet schvalovatelů; ONE_APPROVER nevyžaduje souhlas všech kandidátů úrovně.

## Povinná microvertical ownership matice

| Owner | Vlastní konfigurace, data a policy lifecycle | Veřejný handoff |
|---|---|---|
| Commerce Customer Context | Purchasing limit/default/override, hierarchy, self-approval policy, route, decision a request lifecycle | Verzované evaluation, submit/decide/revalidate/consume kontrakty. |
| Commerce Order | Order intent, candidate/final binding, canonical Order a jeho lifecycle | Skutečné finalization důkazy a receipt; nesmí si sám udělit CCC approval. |
| Pricing | Cenová pravidla, ceny, změnové tolerance a jejich historie | Veřejné Pricing outcomes; nákupní limit nenahrazuje cenovou autoritu. |
| Další skutečně doložený business owner | Vlastní finanční/obchodní výjimky, limity, thresholds a rozhodnutí | Veřejná owner operace; bez inventáře neoznačovat feature za implementovanou. |
| Core / Shell | Core identity, permissions a generic frozen-command mandate / společná UI orchestrace | Technický mechanismus nesmí vlastnit všechny business policies. |

Každý owner musí řídit vytvoření, změnu, ukončení a historii svého nastavení. Jedna tenant obrazovka smí tyto kontrakty koordinovat, nikoliv centralizovat business policy, kopírovat rozhodování do Shell/Symmy nebo vytvořit sdílenou transakci. Pro každý handoff uvést moduleId, entrypointKey, schemaVersion a public exports. Private imports, shared DB a přímé změny cizích approval tabulek jsou nepřípustné.

## Číslované úkoly

1. **BUS-01-T01 — Zafixovat implementaci a aktivaci jednotlivých toků.** Oddělit přítomný kód, published capability, aktivní tenant konfiguraci, PARK specifikaci a prokázaný runtime. Inventář zahrne Purchasing Limits/Approval, Order finalization a jen skutečně registrované finanční či obchodní operace. Chybějící aktivaci neřešit jejím automatickým zapnutím.

2. **BUS-01-T02 — Doložit business trigger a efektivní policy.** U nákupu vypsat Purchase Value, měnu, Counterparty default, Principal override, source revisions a WITHIN_LIMIT/APPROVAL_REQUIRED výsledek. UNLIMITED je explicitní owner rozhodnutí; chybějící policy není unlimited ani automatická žádost o lidské schválení. Neplést jednorázový limit s periodickým budgetem nebo úvěrovým limitem; nepřidávat FX konverzi bez aktivovaného kontraktu.

3. **BUS-01-T03 — Rozebrat hierarchy a skutečnou rozhodovací autoritu.** Pro 1–20 úrovní doložit posloupnost, ONE_APPROVER, eligible candidates, současnou Approver Permission a selfApprovalPolicy. Route eligibility není permission. Vyhodnotit prázdnou/nepoužitelnou route, změnu kandidáta, return/reject, reroute a ukončení platnosti. Počet lidských kroků odvozovat ze zvolené hierarchy, nikoliv z maximálního limitu schématu.

4. **BUS-01-T04 — Prokázat nebo vyvrátit duplicitní Core approval.** Trasovat normální business submit/decide/finalize a zvlášť generic frozen-command cestu. Zahrnout run/propose-only decide Action a identity-bound Order revalidation. Pokud generic approve není dosažitelné, zapsat protidůkaz. Pokud oba mechanismy rozhodují tentýž intent, doložit actor, důvod, mandate, owner request a uživatelské kroky; nepovažovat automatickou revalidation za druhého člověka.

5. **BUS-01-T05 — Specifikovat owner-owned tenant nastavení.** Navrhnout prahy, obchodní tolerance, počet úrovní a self-approval pouze u vlastníka konkrétní domény. Rozlišit změnu konfigurace a použití konfigurace při business operaci. Explicitně určit kdo smí policy změnit, její revision/effectivity a co se stane s již pending žádostmi. Nenavrhovat univerzální přepínač „vypnout všechna schvalování“.

6. **BUS-01-T06 — Doložit immutable intent a Order finalization.** Approval musí odpovídat konkrétní proposal revision/hash, buyerovi, firmě, obchodním podmínkám a canonical Order bindingu. Materiální změna může vyžadovat nové business rozhodnutí; pouhé read/revalidate či recovery nemá automaticky znovu žádat stejný souhlas. Consume nesmí být proveden dvakrát ani na jiné objednávce.

7. **BUS-01-T07 — Oddělit finanční a obchodní výjimky podle ownerů.** U každé skutečně nalezené operace uvést účel prahu: samostatná pravomoc, hard business constraint, cenová tolerance nebo technická authority. Nákupní approval nelze použít jako univerzální autorizaci cen, refundů či jiných finančních operací. Neexistující/plánovanou feature označit jako budoucí scope; žádné nové payment execution nebo central business policy.

8. **BUS-01-T08 — Navrhnout nejmenší odstranění zbytečného review.** Návrh: běžná operace uvnitř explicitní owner policy projde automaticky, business výjimka se schválí jednou v příslušném workflow a následné currentness kontroly běží automaticky. Alternativa: tenant vyžaduje delší business hierarchy nebo review všech vybraných změn. Pro každou variantu uvést počet lidských rozhodnutí a zachované ochrany; rozšíření authority nesmí tenant obejít self-approval volbou.

9. **BUS-01-T09 — Připravit reviewovatelný implementační handoff.** Dodat matici owner/state/permission/policy a klasifikovat nutnou ochranu, vhodnou tenant volbu, chybu konfigurace, duplicitu či nedosažitelnou hypotézu. Napojit generic mechanismus na CORE-02, permissions/actor binding na CORE-01 a vlastnické hranice na ARCH-01. Žádné duplicitní issues pro jednotlivé testy a žádné administrativní uzavření existujících owner nálezů.

## Navržené defaulty a otázky pro PO

Výchozí návrh: WITHIN_LIMIT bez dodatečného business review; APPROVAL_REQUIRED přes nejmenší tenantem výslovně zvolenou hierarchy. U nové hierarchy navrhnout selfApproval DENY, alternativu ALLOW předložit pro konkrétní owner scope a provozní potřebu. Neoznačovat tyto návrhy za dnešní default nebo schválené rozhodnutí. Role potřebná k operaci a aktuální policy se kontrolují vždy.

PO rozhodne scope případného ALLOW, požadované úrovně, cenové/obchodní tolerance a chování při materiální změně již schváleného intentu. Self-approval business výjimky a nezávislé potvrzení změny vlastní authority jsou různé požadavky. Uživatelská preference nesmí překrýt Core ochranu před vlastním zvýšením oprávnění ani cizí tenant/company scope.

## Reálná E2E akceptace

- **BUS-01-C01 — Nákup uvnitř limitu a explicitní konfigurace.** **Stav: NOT_RUN.** Doložit MONETARY_LIMIT pod/na/nad hranicí, UNLIMITED a NO_EFFECTIVE_POLICY. Běžná uvnitř-limitní cesta nevytvoří zbytečný approval request; missing policy je konkrétní konfigurační stav, měnový nesoulad nevyrábí kurz.
- **BUS-01-C02 — Hierarchy a jediný approver úrovně.** **Stav: NOT_RUN.** V autorizovaném aktivním testovacím scope prokázat 1, více a hraničních 20 úrovní. Jeden oprávněný kandidát dokončí právě svou úroveň; další kandidát ani actor bez současné permission nesmí změnit již uzavřené rozhodnutí.
- **BUS-01-C03 — Self-approval a technická ochrana authority.** **Stav: NOT_RUN.** Otestovat CCC DENY/ALLOW, buyer/approver identitu, generic Core command a agent/workload provenance odděleně. Žádný payload actor nesmí zastoupit trusted identitu; ALLOW nesmí povolit vlastní zvýšení oprávnění.
- **BUS-01-C04 — Skutečný počet lidských schválení.** **Stav: NOT_RUN.** Zachytit celý normal business tok a generic command tok se skutečnými receipts. Prokázat zda druhé Core approval vůbec existuje; run/propose-only a identity-bound odmítnutí evidovat jako protidůkaz blanket tvrzení.
- **BUS-01-C05 — Materiální změna, expiry a race.** **Stav: NOT_RUN.** Změnit částku nebo proposal revision po schválení a souběžně rozhodovat po čekání na lock přes expiry hranici. Staré approval nesmí autorizovat jiný intent ani nové rozhodnutí po skutečné expiraci; #1246 znovu ověřit bez předpokladu přetrvávající vady.
- **BUS-01-C06 — Async finalization a lost ACK consume.** **Stav: NOT_RUN.** Pozastavit zpracování mezi business approval a Order consume, ztratit odpověď po commitu a restartovat. Obnovit originální canonical Order/receipt bez druhého consume, nové objednávky nebo opakovaného lidského schválení stejného nezměněného efektu.
- **BUS-01-C07 — Samostatní owneři a veřejné verze.** **Stav: NOT_RUN.** Nezávisle redeployovat CCC, Commerce Order a použitý Pricing owner. Nekompatibilní kontrakt či nedostupný provider zastaví jen relevantní krok; private-import/shared-DB fallback, cizí tenant a nepublikovaný endpoint negativní kontrolou neprojdou.
- **BUS-01-C08 — Obchodní tolerance zůstává u ownera.** **Stav: NOT_RUN.** U skutečně implementované obchodní operace otestovat variantu uvnitř tolerance a výjimku. Změna jiné doménové policy ani Core role nesmí bez owner autority přepsat výsledek. Není-li taková capability aktivní, uvést přesně budoucí akceptaci místo smyšleného pass.

## Dodávka a dokončení

Dodat owner inventory, aktivace/PARK matici, rozhodovací stromy business versus Core, přesné počty lidských kroků, tenant varianty s dopady, cross-owner kontrakty a evidence registry s runtime SHA a skutečnými receipts. Neprovedené native scénáře musí mít konkrétní přístupovou/aktivační blokaci; mock nebo unit test není důkaz funkčního business procesu.

Hotovo znamená podložené analytické zadání a rozhodovací podklady uložené ve working output adresáři. Neznamená to implementaci v Ontos, změnu roadmapy, spuštění finanční transakce ani automatické odstranění existujících kontrol.

## Cross-audit scope routing — 2026-11-26 (závazné)
Tento issue je jediný vykonavatel níže uvedených převzatých požadavků z #38. Větev `audit/2026-11-privacy-tenant-controls`. Původní #38 IDs jsou traceability/coverage requirements **uvnitř existujících** BUS-01-T01/T02/T03; BUS-01-C01/C02/C04; nejsou další runnable work items. Přiřaď každý ID k jednomu existujícímu leaf/case, rozšiř jen chybějící assertion. Jeden společný native průchod/trace pro identické assertion a fingerprint, nikoli dva testy/návrhy. Když se skutečný test nedá vykonat, zapiš NOT_RUN/BLOCKED; žádný fake PASS. #39 vlastní globální graph/cycle/technical dependency audit; #38 pouze své unikátní template/consumer delty. Přečti [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing.json). Závazné i při samostatném issue assignmentu. Žádný product write, PARK/LATER activation ani demo gate.
- **Převzato z [#82](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/BUS-01.md) / `BUS-01-T01` (leaf)** — Verify actual roadmap step/status and existing Approval contracts; PARK/LATER read only for boundary, no design of new workflow or timer.
- **Převzato z [#82](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/BUS-01.md) / `BUS-01-T02` (leaf)** — Identify canonical approval request/proposal/decision/reminder occurrence and authority from accepted source, not inferred from message history.

Scope: Pouze Approval message handoff/occurrence, missing template and stale notification. #19 business review/thresholds/hierarchy; #68/#91 staging cycles; #33 generic delivery. PARK/LATER pouze contract example, ne samostatný runtime audit.. Výstup: cross-audit coverage map source_id → canonical leaf/case + evidence refs + disposition v result.json; review jen v tomto ownerovi.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Canonical owner v této větvi: #19. [Závazný v2 manifest](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). Own approval policy, human thresholds, exact pending read, material approval change and consumption ACK coverage. #68/#91 staged proof and Order commitment chain only; use same execution/receipt; no second Order proof or Core approval engine.

Převzaté přesné coverage z #39 (nikoliv samostatné úkoly; načti `rows[].routes[].requirement` z v2):
- #68: `CRT-01-C03`, `CRT-01-C04`, `CRT-01-C06`

V tomto owner tasku proveď jednu canonical trace/fixture/execution a návrh opravy. Původní požadavky z #39 zůstávají závaznou coverage včetně dependency path, stage/lock/receipt a negative assertions; spoj s již připravenými lokálními leaf/cases. Explicitně zaznamenej COVERED_BY nebo unikátní assertion, exact evidence/owner/conditions a exportuj edges pro #41. Nikdo nesmí založit další worker pro importované ID ani opakovat již doložené assertion. Scope #253 a security zůstávají. 
