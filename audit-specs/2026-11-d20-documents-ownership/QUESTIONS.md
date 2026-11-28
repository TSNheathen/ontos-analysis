# D20 — Doplňující doménové review otázky (13)

**Parent:** [ontos-analysis#104](https://github.com/TechsioCZ/ontos-analysis/issues/104) · **Source:** TechsioCZ/ontos main pouze read-only · **Working:** TechsioCZ/ontos-analysis větev `audit/2026-11-d20-documents-ownership`.

**Povinná doménová review otázka, nikoli nový přijatý produktový requirement.** Všechny výsledky začínají `NOT_REVIEWED`. Doplň jen skutečně nepokrytou D20 delta; jinak `COVERED_BY_EXISTING`, `PENDING_EXTERNAL`, `NO_CHANGE`, `AUTHORITY_CONFLICT`, `DECISION_REQUIRED` nebo `FUTURE_SCOPE` s přesnou evidencí. Nenahrazuje existující leaf/case ID a nemění jejich počet.

**Identifikátory:** `D20-Q01`–`D20-Q13` jsou review otázky, nikoliv GitHub issues. Znak **# se používá výhradně pro GitHub issue číslo**, například [ontos-analysis#109](https://github.com/TechsioCZ/ontos-analysis/issues/109). Zachovat stávajících 11 children, 92 leaf tasks a 81 formálních cases. Žádné nativní issue vazby.

**Proces:** D20-CTRL-01 při preflightu ověří všech 13 mappings, přidělí jen jednomu child; vlastník doloží přesné code/contract evidence, authority a závěr; D20-PROOF-01 mapuje evidence a nezaměňuje otázku za mandatory acceptance; D20-FIX-01 deduplikuje skutečné findings a případné HITL; D20-REPORT-01 nezávisle zkontroluje 13/13 dispositions i v offline HTML. Otázky Q08/Q09/Q11 jsou již naplánované kontroly, nikoli nová testovací práce. Nezavádět PARK/LATER workflow, DMS, V2, scanner, automatické fyzické mazání, central ACL ani demo gate.

**Záznam pro každou otázku:** `question_id, canonical_child, mapped_leaf_ids, mapped_case_ids, authority, code/contract_source_sha, evidence_url_or_pending, interpretation, scope_mode, disposition, requires_PO_decision, owner_handoff, proposed_delta_or_no_change`. Audit nevydává PASS bez důkazu.

### D20-Q01 — Historický Accepted Fact versus trvalá dostupnost bytes (P0; LOCAL_CONTRACT_REVIEW)

**Otázka:** Garantuje historický Accepted Fact jen neměnnou identitu původního Media Assetu, nebo také trvalou možnost získat jeho bytes? Nepředpokládá některý konzument silnější závazek než publikovaný Core kontrakt?

**Jediný odpovědný child:** [ontos-analysis#110](https://github.com/TechsioCZ/ontos-analysis/issues/110), task `D20-CATALOG-01`; **existující leaf:** `D20-CATALOG-01-T07`; **existing cases:** `D20-CATALOG-01-C06`.

**Kontrolní scénář (nepřidává nový case ID):** Catalog committuje Accepted Fact k Media Assetu A; následně může být aktuální přístup odvolán nebo objekt nedostupný. Prověřit, že historie stále ukazuje na A, ale nový download závisí na aktuální autorizaci a skutečně dostupných bytes.

**Evidence / očekávaný výstup:** Exact Catalog history write/read, Core Current/download schema, podmínky dostupnosti a schválené owner/retention odpovědnosti; popsat nevyřčený silnější závazek jako rozhodovací otázku, nikoli jako automatický Launch requirement.

**Scope boundary:** Žádná implicitní nekonečná retention garance, nový DMS, automatické mazání ani nový retention engine.

**Rozhodovací eskalace:** Je-li skutečný aktivní business use-case vyžadující garantované uchování, eskalovat PO/ownerovi; jinak explicitní NO_CHANGE s garantovaným rozsahem.


### D20-Q02 — Jeden Media Asset sdílený více business ownery (P0; LOCAL_OWNER_REVIEW)

**Otázka:** Co přesně se stane, když stejný asset využívá více nezávislých mikrovertikál? Může změna business reference jednoho ownermodulu ovlivnit jinou historickou vazbu, oprávnění nebo povinnosti uchování?

**Jediný odpovědný child:** [ontos-analysis#111](https://github.com/TechsioCZ/ontos-analysis/issues/111), task `D20-BOUNDARY-01`; **existující leaf:** `D20-BOUNDARY-01-T01`, `D20-BOUNDARY-01-T07`, `D20-BOUNDARY-01-T08`; **existing cases:** `D20-BOUNDARY-01-C01`, `D20-BOUNDARY-01-C08`.

**Kontrolní scénář (nepřidává nový case ID):** Catalog má assignment k A a Communications má na A nezávislý historický odkaz. Catalog explicitně přepne živé přiřazení na B. Prověřit, že se bez zvláštního owner rozhodnutí nezmění Communications fakt ani Core bytes/Current a nevznikne sdílený business lifecycle.

**Evidence / očekávaný výstup:** Owner fact/writer matrix a skutečné public link/disclosure handoffy; rozlišit podporovaný scénář od pouze hypotetického consumeru a neoznačit budoucí workflow za implementované.

**Scope boundary:** Žádné nové cross-owner business transakce, společný retention coordinator ani automatické DELETE. Shared access/disclosure důkazy převzít z ontos-analysis#34.

**Rozhodovací eskalace:** Pokud existující owner povinnosti pro shared asset kolidují, explicitní DOMAIN_DECISION_REQUIRED s affected mikrovertikálami.


### D20-Q03 — Core Media Link a business assignment v nesouladu (P0; LOCAL_CONTRACT_REVIEW)

**Otázka:** Je core.media_links technická evidence nepovinná pro Catalog business assignment, nebo je veřejně přijatou precondition? Co se stane, když Catalog assignment ukazuje A a Core Media Link chybí nebo ukazuje B?

**Jediný odpovědný child:** [ontos-analysis#106](https://github.com/TechsioCZ/ontos-analysis/issues/106), task `D20-ID-01`; **existující leaf:** `D20-ID-01-T05`; **existing cases:** `D20-ID-01-C04`.

**Kontrolní scénář (nepřidává nový case ID):** Catalog eviduje business assignment k A, zatímco Core technická vazba je absent/stale/B. Prověřit, kdo vlastní pravdivost business vztahu a zda žádná strana automaticky nedopisuje nebo nepřepisuje cizí persistovaný fact.

**Evidence / očekávaný výstup:** Exact row/schema a owner writer, public ResourceRef contract, přijatý invariants/handoff; doplnit negativní nesoulad do existing D20-ID-01-T05 mapy a předat zjištění Catalog ownerovi bez duplicity.

**Scope boundary:** Žádná automatická obousměrná synchronizace, Core takeover business assignmentu nebo nová univerzální link API.

**Rozhodovací eskalace:** Pokud je precondition nevyřčená a mění chování, vrať konkrétní PO/owner rozhodnutí.


### D20-Q04 — Časová platnost Current V1 a nové stažení (P0; LOCAL_CONTRACT_REVIEW)

**Otázka:** Je owner-issued AVAILABLE Current okamžitý fact, nebo jej konzumenti mylně používají jako trvalý download grant? Kdy je potřeba nová autorizace a nové ověření bytes?

**Jediný odpovědný child:** [ontos-analysis#109](https://github.com/TechsioCZ/ontos-analysis/issues/109), task `D20-CURRENT-01`; **existující leaf:** `D20-CURRENT-01-T01`; **existing cases:** `D20-CURRENT-01-C01`.

**Kontrolní scénář (nepřidává nový case ID):** V T1 Current vrátí AVAILABLE; v T2 se změní oprávnění nebo dostupnost objektu; v T3 vznikne nový GET/HEAD. Prověřit, že starý Current není permanentní oprávnění ani nový důkaz integrity a že se správně vyhodnotí čerstvý request.

**Evidence / očekávaný výstup:** Guarantee matrix currentness/permission vs. HEAD/GET, revocation claim z ontos-analysis#34 a explicitní distinction již probíhajícího autorizovaného streamu; nepřevzít cizí runtime test.

**Scope boundary:** Žádný požadavek neustále reautorizovat již spuštěný stream; žádná nová revize nebo persistent Current pointer.

**Rozhodovací eskalace:** Pokud public contract slibuje delší platnost, označit AUTHORITY_CONFLICT/decision, nikoli domyslet TTL.


### D20-Q05 — Company / Legal Entity změny v čase (P0; LOCAL_CONTRACT_REVIEW)

**Otázka:** Co nastane při změně selected company či business příslušnosti, jestliže Core asset nese původní scope? Může se business přiřazení automaticky stát grantem ke stejným bytes v jiné company?

**Jediný odpovědný child:** [ontos-analysis#110](https://github.com/TechsioCZ/ontos-analysis/issues/110), task `D20-CATALOG-01`; **existující leaf:** `D20-CATALOG-01-T06`; **existing cases:** `D20-CATALOG-01-C05`.

**Kontrolní scénář (nepřidává nový case ID):** Asset A je potvrzen v company A; Catalog user následně operuje v company B nebo přesune business assignment. Prověřit přesný selected-company/subject flow a zákaz implicitního tenant-wide rozšíření či změny immutable owner identity.

**Evidence / očekávaný výstup:** Exact company/Legal Entity fields a předání v Catalog three-phase→Core declared call; identify whether cross-company change is supported, forbidden or UNKNOWN, and use existing D20-CATALOG-01-C05 evidence only.

**Scope boundary:** Žádný automatický asset transfer, company-less inference ani cross-company grant.

**Rozhodovací eskalace:** Zjištěný real cross-company use-case bez schváleného kontraktu = HITL; neimplementovat přenos.


### D20-Q06 — Životnost upload intentu a pozdní retry (P0; LOCAL_CONTRACT_REVIEW)

**Otázka:** Jaký přesný časový/identitní závazek má idempotence po timeoutu, restartu, ztrátě HTTP odpovědi nebo expiraci klíče? Co garantuje Core původnímu intentu a co musí uchovat klient?

**Jediný odpovědný child:** [ontos-analysis#107](https://github.com/TechsioCZ/ontos-analysis/issues/107), task `D20-INGEST-01`; **existující leaf:** `D20-INGEST-01-T02`, `D20-INGEST-01-T07`; **existing cases:** `D20-INGEST-01-C02`.

**Kontrolní scénář (nepřidává nový case ID):** Provider commit je nejistý, klient se vrací s původním mediaAssetId po ztrátě odpovědi, ale nový confirm attempt používá jiný key. Ověřit podmínky reconcile původního účinku, durabilitu IDs a co se stane po expiraci evidence bez dalšího falešného ready či druhého seal.

**Evidence / očekávaný výstup:** Durable action/confirm identities, request-hash conflict, storage read-back, skutečné expiration/cleanup code path a canonical ontos-analysis#34 retry receipt; UNKNOWN nedomýšlet jako neomezené časové SLA.

**Scope boundary:** Žádný nový idempotency datastore, skrytá záruka neomezeného replay nebo druhý upload jako náhradní fix.

**Rozhodovací eskalace:** Pokud je expiry business contract nezakotvený a může měnit efekt, specifikovat minimální PO otázku.


### D20-Q07 — Ready / validní hash není důkaz bezpečnosti obsahu (P0; LOCAL_TRUST_BOUNDARY_REVIEW)

**Otázka:** Neinterpretuje Core, Shell nebo consumer state ready, ověřený SHA256 či klientský MIME jako malware-free, sanitizovaný nebo bezpečný k automatickému zobrazení?

**Jediný odpovědný child:** [ontos-analysis#108](https://github.com/TechsioCZ/ontos-analysis/issues/108), task `D20-AUTH-01`; **existující leaf:** `D20-AUTH-01-T01`, `D20-AUTH-01-T08`; **existing cases:** `D20-AUTH-01-C03`.

**Kontrolní scénář (nepřidává nový case ID):** Zabalený či aktivní soubor má integritně správné bytes a Core vrátí ready/Current. Prověřit, že deklarované oprávnění a integrity claim nejsou vynucením neexistujícího malware scanu nebo práva veřejně zobrazit obsah.

**Evidence / očekávaný výstup:** Public response/status wording, Content-Type/Content-Disposition a downstream render/disclosure assumptions s exact code/issue; EXISTING_COVERAGE_REFERENCE pro společné access proofs ontos-analysis#34.

**Scope boundary:** Nezavádět scanner, MIME policy, preview, public CDN ani Content implementation; nepřisuzovat Core neexistující garanci.

**Rozhodovací eskalace:** Potřeba produkčního scanu nebo bezpečného rendereru je owner-specific follow-up dle roadmapy, nikoli automatická Launch chyba.


### D20-Q08 — Legacy pinless Media Asset po změně schématu (P1; VERIFY_EXISTING)

**Otázka:** Je kompatibilita starších rows bez technického pinu a dodatečných metadat již správně explicitně vyhodnocena? Nevyžaduje se nový paralelní audit?

**Jediný odpovědný child:** [ontos-analysis#109](https://github.com/TechsioCZ/ontos-analysis/issues/109), task `D20-CURRENT-01`; **existující leaf:** `D20-CURRENT-01-T04`; **existing cases:** `D20-CURRENT-01-C04`.

**Kontrolní scénář (nepřidává nový case ID):** Historický ready row nemá stabilní pin; Current a GET mohou legitimně poskytovat různé úrovně garance. Ověřit již naplánovaný D20-CURRENT-01-C04 proti canonical ontos-analysis#77.

**Evidence / očekávaný výstup:** Existing T04/C04 proof a canonical receipt #77, source SHA; pouze označit coverage nebo gap.

**Scope boundary:** Již pokryto v issue #109; žádný nový leaf/case, migrace ani nové testování bez prokázané unikátní delty.

**Rozhodovací eskalace:** Pokud canonical proof chybí, PENDING_EXTERNAL, ne takeover.


### D20-Q09 — Restore / přesun stejných bytes pod nový technický pin (P1; VERIFY_EXISTING)

**Otázka:** Je již v existing pin truth-table vyřešena situace, kdy zůstane SHA256 bytes stejný, ale ETag/versionId se změní po provozní obnově?

**Jediný odpovědný child:** [ontos-analysis#109](https://github.com/TechsioCZ/ontos-analysis/issues/109), task `D20-CURRENT-01`; **existující leaf:** `D20-CURRENT-01-T04`, `D20-CURRENT-01-T07`; **existing cases:** `D20-CURRENT-01-C05`.

**Kontrolní scénář (nepřidává nový case ID):** Stejné bytes jsou na jiném provider key nebo mají nový object version pin. Current může být unverifiable, ačkoli verified GET uspěje. Nepovažovat za automatický invariant violation nebo povolit tichý re-pin.

**Evidence / očekávaný výstup:** Existing T04/T07/C05 and canonical ontos-analysis#77; zaznamenat přesnou provider a identity úroveň.

**Scope boundary:** Již pokryto v issue #109; bez nového restore jobu, re-pinu, migration či fyzického delete.

**Rozhodovací eskalace:** Případná silnější garance zůstává návrhem PO/owner decision.


### D20-Q10 — Výpadek jedné položky v Catalog Current batchi (P1; VERIFY_CONTRACT_CONSEQUENCE)

**Otázka:** Je vědomě akceptován current fail-closed důsledek, že jediná nedoložená owner odpověď způsobí unavailable celého čtení? Není business konzument v rozporu s tímto kontraktem?

**Jediný odpovědný child:** [ontos-analysis#110](https://github.com/TechsioCZ/ontos-analysis/issues/110), task `D20-CATALOG-01`; **existující leaf:** `D20-CATALOG-01-T04`; **existing cases:** `D20-CATALOG-01-C03`.

**Kontrolní scénář (nepřidává nový case ID):** Catalog požaduje A,B; Core nedoloží B nebo vrátí unsolicited entry. Audit potvrdí existující whole-read 503/OWNER_CHECK_REQUIRED a zjistí, zda nějaký reálný consumer předpokládá částečný validní výsledek.

**Evidence / očekávaný výstup:** Existing Catalog truth table T04/C03, exact public response and affected real consumer; new partial response enum/protocol only after explicit decision.

**Scope boundary:** Zachovat současný fail-closed kontrakt; žádná implicitní partial success ani nový public enum.

**Rozhodovací eskalace:** Jen doložená business potřeba může otevřít PO volbu chování; absence potřeby = NO_CHANGE.


### D20-Q11 — Rolling upgrade / různé verze Core a consumer kontraktu (P1; VERIFY_EXTERNAL)

**Otázka:** Je D20 consumer správně omezen na publikovanou exact operation/schemaVersion/served registration při mixed-version rollout a je obecná release kompatibilita kryta existujícím canonical auditem?

**Jediný odpovědný child:** [ontos-analysis#111](https://github.com/TechsioCZ/ontos-analysis/issues/111), task `D20-BOUNDARY-01`; **existující leaf:** `D20-BOUNDARY-01-T03`, `D20-BOUNDARY-01-T04`; **existing cases:** `D20-BOUNDARY-01-C03`.

**Kontrolní scénář (nepřidává nový case ID):** Catalog a Core během rolling deploy nabízí odlišnou schemaVersion/buildMarker. Projít již naplánovanou receiver mismatch C03 a převzít kompatibilní release/graph receipt ontos-analysis#42; bez výjimky silent version fallback.

**Evidence / očekávaný výstup:** Exact hosted receiver proof plus canonical release receipt #42; pokud chybí external receipt, PENDING_EXTERNAL.

**Scope boundary:** Již pokryto v issue #111 se společným auditním ownerem #42; nespouštět nový globální release audit.

**Rozhodovací eskalace:** Chybějící canonical approval řeší #42, nikoli nová D20 architektura.


### D20-Q12 — Neuzavřené uploady a kapacitní preconditions (P1; LOCAL_OPERATIONAL_REVIEW)

**Otázka:** Jaké jsou doložené náklady/limity a očekávaný provozní stav množství reserved, uploaded a aborted multipart pokusů, které se nikdy nedostaly do usable ready?

**Jediný odpovědný child:** [ontos-analysis#112](https://github.com/TechsioCZ/ontos-analysis/issues/112), task `D20-OPS-01`; **existující leaf:** `D20-OPS-01-T05`; **existing cases:** `D20-OPS-01-C04`.

**Kontrolní scénář (nepřidává nový case ID):** Klient vytvoří mnoho reserved/uploaded intentů, část multipartů zůstane nedokončená. Audit určí skutečně uplatňované technické ingress/storage/worker limity, metriky a owner-gate; neslibuje neomezenou kapacitu ani automatický cleanup.

**Evidence / očekávaný výstup:** Existing OPS T05 technical limits, INGEST T05 failure-state mapa, config fingerprint, reprodukovatelné non-destructive counts a neznámé provider kvóty jako UNKNOWN.

**Scope boundary:** Žádné automatické fyzické mazání ani nový garbage collection/retention engine; nevyhlašovat product cap bez PO.

**Rozhodovací eskalace:** Pokud je potřeba cap/cleanup policy, separátní owner/roadmap/HITL, nikoliv Launch precondition vzniklá odhadem.


### D20-Q13 — Auditovatelnost incidentů bez úniku citlivých dat (P1; LOCAL_DIAGNOSTIC_REVIEW)

**Otázka:** Lze z existujících bezpečných logů/trace propojit upload→confirm→Current→download/integrity failure s actor/tenant/asset/intent bez zveřejnění obsahu, provider secrets či soukromých dokumentů?

**Jediný odpovědný child:** [ontos-analysis#112](https://github.com/TechsioCZ/ontos-analysis/issues/112), task `D20-OPS-01`; **existující leaf:** `D20-OPS-01-T07`; **existing cases:** `D20-OPS-01-C06`.

**Kontrolní scénář (nepřidává nový case ID):** Upload vrátí uncertain, pozdější Current je unverifiable a GET nahlásí integrity failure. Prověřit existující correlation IDs a redaction pravidla; pokud chybí, přesný diagnostic gap v D20 nebo odkaz na canonical owner.

**Evidence / očekávaný výstup:** Existing OPS T07 log privacy review, INGEST T02 intent correlation, ontos-analysis#34/#77 receipts; jen redigovaný shape/field map, bez čtení produkčních logů a payloadů.

**Scope boundary:** Žádné nové centrální observability řešení ani inventovaný audit-log/SIEM požadavek.

**Rozhodovací eskalace:** Je-li log correlation nutná pro povinné D20 recovery a chybí, návrh minimální owner-local opravy; jinak NO_CHANGE/EXTERNAL_REFERENCE.


