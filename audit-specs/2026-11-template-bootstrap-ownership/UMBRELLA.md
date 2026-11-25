<!-- ontos-analysis:template-bootstrap-ownership:ROOT:2026-11-25 -->
# Audit: template bootstrap, truthful attribution, owner-local lifecycle
**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, [`audit/2026-11-template-bootstrap-ownership`](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-template-bootstrap-ownership). **SOURCE / READ ONLY:** `TechsioCZ/ontos`, aktuální main připnutý při skutečném runu; přípravná reference [252697d0](https://github.com/TechsioCZ/ontos/commit/252697d09f4182e38005a2d9d6d722ae3f2e4c33). **Audit NOT_STARTED; preflight NOT_RUN.**

## Mandát PO a scope
Dev/QA hlásí, že demo vyžaduje tenant-local template revision a skutečného lidského autora, ale při aktivaci Communications chybí mechanismus vytvoření revizí. Demo je na jiném účtu/repu, agenti k němu nemají a nebudou mít přístup. Je to REPORTED_UNVERIFIED, nikoli prokázaný stav Ontos main. TechsioCZ/ontos#1398 dovoluje owner-code revize; neodvozovat povinné tenant DB kopie ani falešného autora. Prověřit 30 konkrétních oblastí předchozího seznamu, zejména lifecycle, autorství, runtime identities, první použití, upgrade, recovery a source contracts. Návrhy až na leaf, file/symbol, schema/kontrakt, actor/scope, migration, rollout, test assertions. Neměnit produkt ani jeho GitHub metadata; navržené změny pouze v analysis.
**PO: (ne)provedené testování nepřístupného dema NENÍ blocker uzavření implementovaných issues v Ontos, DEV DONE_READY ani následného Closed/Done.** Demo evidovat NOT_RUN/REPORTED_UNVERIFIED, required_for_implementation_closure=false. Nečekat na přístup, neeskalovat jako blocker. Skutečné main vady a chybějící povinné owner/native acceptance podle aktuálního scope mohou bránit doporučení closure. FAIL zůstává FAIL; demo není důkaz PASS. Auditní agent pouze doporučuje uzavření, nikdy Ontos issue sám nemění.

## Nepřekročitelné hranice
Každá MicroVertical je skutečný owner canonical data/config, decisions, policies, persistence/migrations, events a lifecycle, se samostatnou kompatibilní release hranicí. Core neutrální identity/permissions/outbox, nikoli univerzální business policy nebo author registry. Žádné cross-owner SQL/private imports/shared business transaction/centrální business store. Zdrojový owner drží fakta a důvod komunikace; Communications šablonu, výběr, intent a historii; Auth token, Privacy eligibility, transport provider effect; Content marketing, Media bytes, Billing doklad. Explicitní legitimní public dependencies jsou povolené; izolovat dopad výpadku. Tenant volby jen owner-owned, návrhy označit PROPOSED a neobcházet zákonné, bezpečnostní nebo auditní invarianty. Žádné auto-delete, falešná osoba/approval, auto-activation PARK/LATER.
`app/verticals`, `app/packages`, `app/apps`, produktové `docs` jsou v SOURCE Ontos, ne v cwd analysis. Absence souboru v analysis není důkaz chybějící feature. Žádný write, commit/branch/PR/issue/comment/label/status, deployment ani auto-fix v Ontos. Existující testy pouze v izolované dočasné kopii mimo source checkout, bez live efektů/cloud/deploy. Případně NOT_RUN/BLOCKED pro skutečně požadované nedostupné prostředí, ne demo. Nečíst/aktivovat projektové přílohy bez souhlasu.
## Prime Agent
Převezmi metodiku větví [C→D](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-c-to-d-e2e) a [Privacy](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls); nový run, actual working SHA/source SHA, hashes, safe preflight; 4 subagenti max včetně review, jeden coordinator, konečné dávky; primary pass, critical review, jedno cílené doplnění a jeden technický resume; dva stejné pokusy bez nové evidence STOP. Neobnovovat staré sessions, goals a results. CTRL-01 před feature work, CTRL-02 po terminálních výsledcích. Handoff odkazy nejsou blocking dependencies. Nepřenášet jiné scope/PO výjimky. 
- [Vstupní prompt](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/initial-prompt-template-bootstrap-ownership.md)
- [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/PROCESS.md)
- [Show-me HTML — mapa zadání](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/report/show-me-template-bootstrap-ownership.html) (přípravný artefakt, nikoli runtime důkaz)
- [Task index](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/task-index.json)
- Output: `ontos-analysis-output-2026-11-template-bootstrap-ownership/runs/<run_id>/`.
- Použít současné TechsioCZ/ontos#253 a kvalifikované issues/Accepted ADR; scope status NOW/PARK/LATER/TRACKING neaktivovat. Doložené main pozorování vs design vs hypotéza vs návrh vs executed test. Cross-reference již objednaného auditu #12 (zejména #21,#24,#27,#33,#34,#36) a #1; neslučovat výsledky ani zakládat duplicitní produktové fixes. 
## Completion
Každý leaf: exact source SHA/path/lines, relevantní issue/currentness, gate/actor attribution a owner, classification + evidence, dopad, KEEP/SIMPLIFY/TENANT_OPTION/FIX/INVESTIGATE, proposal nebo odůvodněné no change, GWT+assertions+test level a status, closure recommendation per product issue. Evidence PASS/FAIL/BLOCKED/NOT_RUN oddělit od SEALED analytického tasku. CTRL-02 sjednotí výsledky, final offline HTML dle [show-me](https://github.com/humanlayer/skills/tree/main/plugins/show-me), explicitní demo exclusion, HITL a stop. Žádné nativní subissue/dependency linkování; pouze textový index. 
## Root structure — 33 přímých logických children (bez nativních vazeb)
198 leaf tasks, 133 navržených akceptačních scénářů, všechny NOT_RUN. Kategorie jsou pouze navigace. 

### Řízení a architektura
- [ ] [#49 — CTRL-01: Kontrolní preflight, dvě repa, připnuté autority a konečný RLM plán](https://github.com/TechsioCZ/ontos-analysis/issues/49) · 6 leaves / 4 cases
- [ ] [#50 — ARCH-01: Samostatné MicroVertical ownership, dependency a failure isolation](https://github.com/TechsioCZ/ontos-analysis/issues/50) · 6 leaves / 4 cases

### Communications a Auth
- [ ] [#51 — COM-01: První aktivace Communications a použitelný katalog](https://github.com/TechsioCZ/ontos-analysis/issues/51) · 6 leaves / 4 cases
- [ ] [#52 — COM-02: Výchozí texty, tenantové úpravy a pravdivá provenance](https://github.com/TechsioCZ/ontos-analysis/issues/52) · 6 leaves / 4 cases
- [ ] [#53 — COM-03: Příprava, schválení a aktivace revizí bez falešných approvals](https://github.com/TechsioCZ/ontos-analysis/issues/53) · 6 leaves / 4 cases
- [ ] [#54 — COM-04: CS/EN lokalizace a tenantová A/B policy](https://github.com/TechsioCZ/ontos-analysis/issues/54) · 6 leaves / 5 cases
- [ ] [#55 — COM-05: Legal Entity, brand a template scope bez kartézských kopií](https://github.com/TechsioCZ/ontos-analysis/issues/55) · 6 leaves / 4 cases
- [ ] [#56 — AUTH-01: Verification e-mail při registraci a první tenant](https://github.com/TechsioCZ/ontos-analysis/issues/56) · 6 leaves / 4 cases
- [ ] [#59 — AUTH-02: Reset hesla bez schvalovacího deadlocku](https://github.com/TechsioCZ/ontos-analysis/issues/59) · 6 leaves / 4 cases
- [ ] [#61 — AUTH-03: OTP: krátká platnost, retry a nezávislá připravenost](https://github.com/TechsioCZ/ontos-analysis/issues/61) · 6 leaves / 4 cases
- [ ] [#63 — AUTH-04: Counterparty pozvánka, první přístup, resend/revoke/claim](https://github.com/TechsioCZ/ontos-analysis/issues/63) · 6 leaves / 4 cases
- [ ] [#65 — COM-06: Privacy eligibility před ověřením adresy a vznikem Party](https://github.com/TechsioCZ/ontos-analysis/issues/65) · 6 leaves / 4 cases
- [ ] [#67 — COM-07: Oprava konfigurace, technical retry, reconciliation a explicit resend](https://github.com/TechsioCZ/ontos-analysis/issues/67) · 6 leaves / 4 cases
- [ ] [#70 — COM-08: Upgrade šablon, immutable historie a bezpečný preview](https://github.com/TechsioCZ/ontos-analysis/issues/70) · 6 leaves / 4 cases

### Core, provoz, import
- [ ] [#72 — CORE-01: Human-only created_by/assigned_by/recorded_by a role revize](https://github.com/TechsioCZ/ontos-analysis/issues/72) · 6 leaves / 4 cases
- [ ] [#73 — CORE-02: Automatické založení portálového přístupu a atribuce](https://github.com/TechsioCZ/ontos-analysis/issues/73) · 6 leaves / 4 cases
- [ ] [#74 — CORE-03: System/Service identity, workload binding a owner-local bootstrap](https://github.com/TechsioCZ/ontos-analysis/issues/74) · 6 leaves / 4 cases
- [ ] [#75 — OPS-01: Module credentials, bindings a samostatný deployment preflight](https://github.com/TechsioCZ/ontos-analysis/issues/75) · 6 leaves / 4 cases
- [ ] [#76 — PAY-01: Payment notification relay, webhook a reconciliation identity](https://github.com/TechsioCZ/ontos-analysis/issues/76) · 6 leaves / 4 cases
- [ ] [#77 — MEDIA-01: Core Media integrity workload a chybějící enrollment](https://github.com/TechsioCZ/ontos-analysis/issues/77) · 6 leaves / 4 cases
- [ ] [#78 — OPS-02: Upgrade existujících tenantů: adoption nových capabilities](https://github.com/TechsioCZ/ontos-analysis/issues/78) · 6 leaves / 4 cases
- [ ] [#79 — INT-01: Import, synchronizace a migrace: původní autor vs executor](https://github.com/TechsioCZ/ontos-analysis/issues/79) · 6 leaves / 4 cases

### Content a projekce
- [ ] [#80 — CNT-01: Content: dodané texty, výběr variant a publish](https://github.com/TechsioCZ/ontos-analysis/issues/80) · 6 leaves / 4 cases
- [ ] [#81 — CNT-02: První načtení a obnova Search/Publication/Storefront projekcí](https://github.com/TechsioCZ/ontos-analysis/issues/81) · 6 leaves / 4 cases

### Navazující business domény
- [ ] [#82 — BUS-01: Purchasing Approval: žádosti, rozhodnutí, reminders a escalation](https://github.com/TechsioCZ/ontos-analysis/issues/82) · 6 leaves / 4 cases
- [ ] [#83 — BUS-02: Order confirmation a následné Order zprávy](https://github.com/TechsioCZ/ontos-analysis/issues/83) · 6 leaves / 4 cases
- [ ] [#84 — BUS-03: Guest purchase bez fiktivního účtu/Principala příjemce](https://github.com/TechsioCZ/ontos-analysis/issues/84) · 6 leaves / 4 cases
- [ ] [#85 — BUS-04: Payment zprávy a automatické payment occurrence](https://github.com/TechsioCZ/ontos-analysis/issues/85) · 6 leaves / 4 cases
- [ ] [#86 — BUS-05: Fulfillment/Shipping: expedice, tracking, doručení](https://github.com/TechsioCZ/ontos-analysis/issues/86) · 6 leaves / 4 cases
- [ ] [#87 — BUS-06: Billing: faktury, přílohy a doprovodná komunikace](https://github.com/TechsioCZ/ontos-analysis/issues/87) · 6 leaves / 4 cases
- [ ] [#88 — BUS-07: Claim/Aftercare: evidence, stavy a resolution messages](https://github.com/TechsioCZ/ontos-analysis/issues/88) · 6 leaves / 4 cases
- [ ] [#89 — BUS-08: Dokumentové odkazy, přílohy a zákaznická historie](https://github.com/TechsioCZ/ontos-analysis/issues/89) · 6 leaves / 4 cases

### Finální konsolidace
- [ ] [#90 — CTRL-02: Finální evidence, nezávislé review, closure verdicts a show-me report](https://github.com/TechsioCZ/ontos-analysis/issues/90) · 6 leaves / 4 cases

### Copy/paste root structure
```text
#38
  #49
  #50
  #51
  #52
  #53
  #54
  #55
  #56
  #59
  #61
  #63
  #65
  #67
  #70
  #72
  #73
  #74
  #75
  #76
  #77
  #78
  #79
  #80
  #81
  #82
  #83
  #84
  #85
  #86
  #87
  #88
  #89
  #90
```

[ROOT-STRUCTURE.txt](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/ROOT-STRUCTURE.txt). Žádné nativní vztahy ani bash script.