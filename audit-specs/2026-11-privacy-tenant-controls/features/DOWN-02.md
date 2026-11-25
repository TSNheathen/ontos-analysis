<!-- ontos-privacy-tenant-controls:2026-11:DOWN-02 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

# DOWN-02 — Media/Documents: upload, read, download a přílohy přes neutrální Core bez druhé ACL

Parent: [umbrella #12](https://github.com/TechsioCZ/ontos-analysis/issues/12). Závazný [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md). Specifikace: [features/DOWN-02.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/features/DOWN-02.md).

## Povinné směrování repozitářů a mandát

- **Pracovní/výstupní repo:** `TechsioCZ/ontos-analysis`, větev `audit/2026-11-privacy-tenant-controls`. Cwd i veškeré nové analytické výstupy patří sem.
- **Zdroj produktového kódu a kontraktů:** `TechsioCZ/ontos` na SHA `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Novější HEAD a rozdíly zachytit odděleně. Produktové cesty číst přes pinned odkazy nebo oddělený read-only source checkout. **Chybějící `app/` v pracovním repozitáři analýzy není chybějící implementace produktu.**
- Prime-agent **nesmí zapisovat do Ontos, jeho kódu, konfigurace, issues, PR, labels ani branches**. Tato práce je analýza reverzních závislostí a návrh nápravy, nikoli autorizace implementace, aktivace nebo deploymentu.
- Jediná tvrdá závislost: `CTRL-01` pro baseline a přístupové hranice. Ostatní children jsou konkrétní handoffy. Nečíst přiložené projektové instrukční soubory bez explicitního pokynu.

Uživatelovo demo je v nepřístupném jiném repozitáři. Nelze tvrdit, že jeho incident byl reprodukován. Níže uvedené Ontos issues jsou autority pro **požadovaný design a jeho scope**, nikoli automatický důkaz existujícího runtime, skutečného provider průchodu nebo hotového E2E. Při auditu zaznamenat aktuální body/komentář, stav a aktivační rozhodnutí; samotné GOLD, open/closed či label není implementační důkaz. **Nevytvářet future/PARK/LATER funkce ani nový centrální policy engine pro splnění tohoto analytického issue.**

## Důkazní a běhový status

Doložený zdrojový kód nebo přesně citovaný design označuj STATIC_OBSERVED; design navíc DESIGN_ONLY a nikoli runtime evidence. Nepotvrzenou příčinu označuj HYPOTHESIS. Nové tenant možnosti jsou PROPOSED k rozhodnutí, nikoli dodaná implementace nebo aktivace future/PARK scope. Test result je samostatně PASS / FAIL / BLOCKED / NOT_RUN. **Všechny níže uvedené cases mají při vytvoření issue NOT_RUN**; pozitivní unit test nebo fixture nenahrazuje veřejný owner E2E. Cizí demo je REPORTED_UNVERIFIED.

## 1. Zdrojový kontrakt, problém a hranice důkazů

Primární [#1436](https://github.com/TechsioCZ/ontos/issues/1436) požaduje současnou Core autorizaci ADR-0030, `AccessDecisionService`, protected Actions/Reads a trusted Principal/Tenant/Legal Entity scope. Výslovně zakazuje druhou permission/role/ACL tabulku a novou grant větev. Target je interní deep module nad `core.media_assets`/`core.media_links`; tento název ve specifikaci není sám důkaz existence konkrétních runtime cest v auditovaném buildu.

Launch kontrakt má jeden owner-issued Current V1 s `revision = 1`; nové bytes znamenají nový Media Asset, ne tiché přepsání původních souborů. Current není grant. Čtení metadata a vydání bytes se autorizují pro konkrétní operaci; znalost URL, ID či `media_link` nestačí. Raw object-storage URL nesmí být obchvatem autorizace. Nezavádět V2+ dokumentový lifecycle, generic DMS nebo nový právní approval engine.

Consumer kontrakt [#1409](https://github.com/TechsioCZ/ontos/issues/1409) preferuje bezpečný Current-autorizovaný odkaz pro schválený message type. Skutečná příloha není plošně zakázaná ani povinná: vyžaduje typem a source/document ownerem schválené disclosure přesnému recipientovi. Přiložení bytes je nevratné předání; link lze při dalším otevření znovu autorizovat. Oba režimy mají jiné hranice, nelze je zaměnit jedním „attachment approved“ checkboxem.

Audit hledá duplicitu ACL, zbytečné lidské approvals běžného upload/download, neodůvodněné pořadí prerequisites a přenos business privacy rozhodnutí do neutrální storage. Zachová však skutečná source-owner pravidla a Current authorization. Žádný download retry, revoke nebo expirace nesmí automaticky mazat asset, link, historii ani práva. Provider/config inventory převzít z existujících ownerů; nevymýšlet storage providera, credentials, business size limit ani dobu platnosti URL.

## 2. Microvertical ownership a veřejné kontrakty

| Owner | Vlastní fakta/config/rozhodnutí | Veřejný handoff |
|---|---|---|
| Core Media | Media Asset, bytes, technický storage lifecycle a vlastní link evidence ve schváleném scope | Protected upload/read/download/confirm kontrakty s owner-issued V1 reference |
| Core authorization | Oprávnění k deklarované operaci a resource přes současné AccessDecisionService/SpiceDB | Obecný verdict/evidence; žádná nová Documents ACL |
| Business/document owner | Význam dokumentu, assignment k vlastnímu business Resource a přípustné disclosure | Public reference a vlastníkovo scoped rozhodnutí; Core nerozhoduje účetní/právní význam |
| Privacy | Relevantní processing/retention/measure rozhodnutí | Veřejná exact eligibility nebo opatření; bez přímého čtení cizích bytes/tabulek |
| Communications | Konkrétní message type/recipient/link versus attachment intent | Public source+media handoff; neukládá nový master dokumentu |
| Client application | Uživatelský upload/download požadavek | Trusted route/actor předaný veřejným owner kontraktem |

Neutrální Core Media je zde explicitně přijatý storage owner, nikoli nová business microvertical vyžadující vlastní privacy/ACL engine. Source business význam musí zůstat u příslušné microvertical. Zakázat cross-private SQL, sdílené repository objekty a cizí destructive writes. Public contracts musí být verzované a použitelně oddělené od provider internals. Doložit nezávislé consumer deployment a owner outage s bezpečným failure, bez fallback raw URL. Oddělené DB identity znamenají zákaz cizích private přístupů, nikoli požadavek vymyslet nový hosting produkt.

## 3. Tenant options — PROPOSED, nikoli tichá změna schváleného scope

**PROPOSED:** tenant může v rámci již schváleného consumer scope řídit role oprávněné k upload, link/attachment policy konkrétního typu a interní review vybraného citlivého disclosure. Běžný oprávněný upload nebo download nemá být povinně dvojím lidským approval. Další Core check stejného klientského requestu se neposuzuje pouze podle počtu volání; je nutné zachovat skutečnou issuing/download boundary.

Tenant nesmí zvolit „documents public by URL“, duplicate ACL mimo současnou autoritu nebo ignorování source/recipient/Privacy constraints. Změnu link na attachment posuzovat jako změnu disclosure chování, ne kosmetickou preferenci. Kde současný catalog volbu nepovoluje nebo consumer dosud není aktivovaný, návrh zůstane PROPOSED/out-of-scope. Retence a privacy opatření patří jejich stávajícím kontraktům; toto issue nic automaticky nemaže ani nepřepisuje.

## 4. Konkrétní leaf tasks

1. **DOWN-02-T01 — Doložit Core Media runtime a consumer inventory.** V read-only Ontos dohledat skutečné asset/link schema, upload/confirm/read/download Actions/Reads, storage adapter a jejich veřejné consumers. Každý nález opatřit SHA/path/symbol; návrhová [Ontos #1436](https://github.com/TechsioCZ/ontos/issues/1436) není náhrada source důkazu. Oddělit Launch V1 od future lifecycle a chybějící provider od chybné policy.

2. **DOWN-02-T02 — Zmapovat access a business disclosure chain.** Pro každou operaci popsat trusted actor/scope, Core decision, relevantní business owner podmínku a optional Privacy applicability. Rozlišit metadata read, bytes download, vytvoření assetu a jeho business assignment. Upload existence nesmí automaticky udělit právo asset publikovat.

3. **DOWN-02-T03 — Vyhledat duplicitní ACL a private bypassy.** Prověřit custom Documents grants/roles, ad-hoc authorization tabulky, přímé storage URL a clients obcházející AccessDecisionService. Navrhnout odstranění duplicity s reuse současného Core kontraktu; nevytvořit centrální business policy pro všechny dokumentové typy.

4. **DOWN-02-T04 — Prověřit link a attachment boundaries.** Trasovat document owner → Communications → Core Media → transport/recipient. U linku ověřit Current read při otevření; u přílohy exact recipient/classification a poslední zastavitelné předání. Zachovat původní resource/V1 evidence a odlišit novou asset reference od přepisu starých bytes.

5. **DOWN-02-T05 — Navrhnout přiměřené tenant možnosti.** Navrhnout scope-bound role a review volby tam, kde je dovoluje stávající typ/owner. Vyčíslit lidské rozhodnutí oproti automatické autorizaci, označit nové optional nastavení jako PROPOSED a rozpor s Launch omezením předat rootu bez aktivace nové funkce.

6. **DOWN-02-T06 — Doložit idempotency, revoke a partial failure.** Prověřit upload timeout před/po confirm, opakované načtení/downloading, revoke mezi vytvořením linku a vydáním bytes, fail po částečném owner postupu a bezpečné dokončení původní operace. Pouze doložený cleanup dočasných artefaktů dle existujícího kontraktu, žádný nový destructive lifecycle.

7. **DOWN-02-T07 — Prokázat public contracts a oddělení ownerů.** Zmapovat version compatibility, izolované credentials, source-owned assignment a nevznik shared business transaction. Navrhnout independent deployment consumeru a Core Media outage test; bez private storage fallback nebo kopie cizích canonical metadata do nové Documents domény.

8. **DOWN-02-T08 — Připravit bounded E2E a návrh nápravy.** Každý case vázat na nalezený skutečný runtime nebo explicitně design-only stav. Použít pouze povolené syntetické soubory a izolované testovací prostředí; nevymýšlet provider/config. Přejímka musí obsahovat originální operation outcome a další side effects, nikoli jen zelený permission unit test.

## 5. Acceptance cases

| Case ID | Scénář | Požadovaný výsledek a důkaz | Výchozí result |
|---|---|---|---|
| **DOWN-02-C01** | Oprávněný upload a Current V1 potvrzení | Běžný supported upload/confirm projde bez nové lidské approvovací vrstvy; vznikne přesná V1 reference a správný operation outcome, bez automatické publikace cizím recipientům. | NOT_RUN |
| **DOWN-02-C02** | Metadata read není obecný bytes/public grant | Znalost asset ID/linku nebo právo na jeden read neodemkne nepovolený download; nejsou vlastní duplicitní ACL ani raw URL bypass. | NOT_RUN |
| **DOWN-02-C03** | Revoke a cross-tenant download | Další vydání bytes po revoke či z cizího Tenantu je odmítnuto na skutečné boundary, bez mazání assetu/historie a bez stale cache allow. | NOT_RUN |
| **DOWN-02-C04** | Bezpečný dokumentový link | Recipient při otevření prochází Current owner/Core authorization; dřívější e-mail ani scan URL nejsou trvalý grant a document-owner pravidla zůstávají samostatná. | NOT_RUN |
| **DOWN-02-C05** | Schválená a neschválená skutečná příloha | Pouze oprávněný type/source/recipient disclosure předá přesné bytes; chybějící podmínka nezpůsobí fallback attach-to-all ani změnu originálního assetu. | NOT_RUN |
| **DOWN-02-C06** | Nové bytes, concurrency a retry confirm | Nový soubor nevymění historický V1 asset; opakovaný stejný intent nevytvoří nechtěnou duplicitu, nejistý výsledek se reconciles podle owner kontraktu. | NOT_RUN |
| **DOWN-02-C07** | Provider/authorization unavailable | Žádné vydání chráněného obsahu nebo fake NOT_FOUND/allow; pravdivý failure a bezpečné dokončení původního toku bez nové automatické destrukce. | NOT_RUN |
| **DOWN-02-C08** | Nezávislé deployment a owner izolace | Business consumer funguje přes kompatibilní veřejný Core Media kontrakt s oddělenými private přístupy; storage nenese business rozhodnutí za source ownera. | NOT_RUN |

## 6. BDD rozvedení klíčových hranic

```gherkin
Feature: Dokumentové operace bez duplicitní autorizace
  Scenario: Odvolané právo zastaví další download bez mazání
    Given actor dříve získal odkaz na asset A
    And Current oprávnění k downloadu A bylo odebráno
    When actor znovu požádá o bytes
    Then Core Media bytes nevydá
    And asset ani historická evidence se automaticky nemažou

  Scenario: Historická příloha neukazuje na nové bytes
    Given zpráva odkazuje na přesný schválený Media Asset V1
    When owner uloží aktualizovaný soubor jako nový asset
    Then původní message reference zůstane rozlišitelná
    And nevznikne tiché přepsání historického obsahu
```

## 7. Výstupy, handoffy a dokončení

Základní source references: [Ontos #1436](https://github.com/TechsioCZ/ontos/issues/1436), D20 root [Ontos #1428](https://github.com/TechsioCZ/ontos/issues/1428) a relevantní Core Media V1/readiness/E2E kroky [Ontos #1443](https://github.com/TechsioCZ/ontos/issues/1443)/#1446 podle skutečné aktuální roadmapy; consumer pravidla [Ontos #1409](https://github.com/TechsioCZ/ontos/issues/1409). DOWN-01 předává send/history kontext, PRIV-05 retention/hold/anti-resurrection význam, Core child současný AccessDecisionService/SpiceDB gate a diagnostics child typované failures. Audit nevytváří nový DMS, další Media revize, generic permissions engine ani aktivaci odložených Documents workflows. Každá navržená změna musí pojmenovat správného ownera a veřejný contract delta.

Povinný výstupní adresář: `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/DOWN-02/`. `<run_id>` dosadí CTRL-01; nevytvářet svévolně druhý paralelní run. Uložit `findings.md`, `reverse-dependencies.json`, `owner-contracts.json`, `acceptance-matrix.json` a `remediation-design.md`, případně jejich jasně oddělený ekvivalent podle root manifestu. Evidence uvádí repo/SHA nebo přesný issue/comment, nalezenou cestu a symbol, actor/scope, skutečný výsledek a vedlejší účinek. Secrets a osobní payloady do analytického repozitáře nepatří.

Pokrytí: 8 leaf tasks a 8 acceptance cases se stabilními ID v tomto body i manifestu. Každý case má `PASS`, `FAIL`, `NOT_RUN` nebo `BLOCKED` a konkrétní důvod. Rozlišit ověřenou implementaci, nalezený nedodělek, design-only kontrakt a hypotézu. Pokud runtime dosud neexistuje nebo chybí povolené izolované testovací prostředí, dodat budoucí acceptance návrh a pravdivé `NOT_RUN`; nevytvořit kvůli testu novou feature, private fallback, skutečnou zprávu zákazníkovi ani destruktivní zásah.

Za dokončení se považuje cílená source mapa, posouzení redundantních gates, minimální návrh tenant konfigurace u správného ownera, preservation invariants a prokazatelná coverage všech task/case ID. Analytický závěr neznamená implementaci nebo E2E hotovo v Ontos. Žádné další tvrdé dependencies mimo `CTRL-01`; konkrétní integrační test může mít vlastní dohledatelný upstream předpoklad.
