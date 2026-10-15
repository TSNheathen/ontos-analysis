## GOLD — domain-modeling reviewed

### A. Executive summary

`P0_PARTY_REGISTRY` definuje Foundational Module `party.registry` jako tenant-scoped **System of Record pro sdílenou identitu reálných osob a organizací a související identity-relevant business facts**, které musí být konzistentní napříč OntOS moduly.

Party Registry odpovídá především na otázky:

- **Kdo je tento reálný subjekt v rámci tohoto tenantu?** → `Party`
- **Jaké oficiální identifikátory a kontaktní údaje o něm evidujeme?** → `Official Identifiers`, `Contact Points`
- **Jak tento subjekt souvisí s jinými Party?** → `Party Relationships`
- **Je tato Party obchodní/smluvní protistranou konkrétní managed Legal Entity a v jaké roli?** → `Counterparty` + `Counterparty Roles`
- **Známe incoming candidate už jako existující Party?** → `Party Matching`
- **Jak opravíme chybný identity fact?** → `Party Correction`
- **Jak bezpečně sjednotíme potvrzené duplicate Party?** → `Party Merge`
- **Jak použijeme externí evidence bez předání ownershipu providerovi?** → `Party External Data`
- **Jak najdeme již známou Party/Counterparty?** → Party/Counterparty Search semantics
- **Jak přejdeme z legacy CRM identity na cílový model?** → Party Migration

Party Registry **není** autentizační model, permission model ani registry managed Legal Entities.

Základní doménové rozlišení je:

- **Party** = „Kdo je tento reálný subjekt?“
- **Counterparty** = „Jaký durable commercial/contractual context má tato Party vůči jedné konkrétní managed Legal Entity?“
- **Counterparty Role** = „Jakou konkrétní business roli má nebo měla v tomto contextu?“
- **Principal** = „Kdo je systémový aktér pro authentication, authorization, invocation a audit?“
- **Managed Legal Entity** = tenantem spravovaná accounting/operating company; není automaticky Party.

Tyto concepts se nesmějí slučovat ani nahrazovat jeden druhým.

Business, import, migration nebo integration flow mohou **iniciovat Party Candidate / požadavek na použití či vytvoření Party**, ale nesmějí si samy vytvořit alternativní canonical identity. Canonical Matching/Create decision a společné invarianty vždy vlastní `party.registry`.

V1 Party Types jsou `PERSON`, `ORGANIZATION`, `UNRESOLVED`. `UNRESOLVED` znamená jeden konkrétní reálný subjekt, jehož typ zatím neumíme bezpečně určit — není to generic staging row.

V1 Counterparty Role Types jsou `CUSTOMER` a `SUPPLIER`. Role jsou scoped ke konkrétní managed Legal Entity, mohou koexistovat a mají vlastní temporal lifecycle. Counterparty samotná je durable context Party + Legal Entity a ve V1 nemá vlastní explicitní archive/end lifecycle.

Matching používá outcomes `MATCHED`, `NO_MATCH`, `AMBIGUOUS`. Automatický `MATCHED` je dovolen pouze explicitně bezpečnou authoritative Match Rule; weak signals samy automatický match nevytvářejí. Nejasnost se řeší explicitním review, nikoli hádáním.

Potvrzený Merge zachová jednu canonical survivor Party a absorbované Party IDs jako trvale resolvovatelné aliases/redirects. Historical references a business snapshots se nesmějí rozbít ani přepsat.

Party Correction opravuje potvrzeně chybný identity fact jedné Party; enrichment, legitimní lifecycle změna a merge duplicity zůstávají odlišné procesy.

Externí zdroje, včetně V1 ARES use-casu, dodávají provenance-backed evidence. Authority se vyhodnocuje **po jednotlivých facts** a canonical state vždy rozhoduje Party Registry přes vlastní lifecycle pravidla.

Party Registry vlastní business search semantics/descriptors; Core Search vlastní fyzickou search projekci/index, obecný query mechanismus a standardní authorization gate.

Legacy CRM customer/contact data jsou migrační evidence, nikoli cílový canonical model. Migrace používá Matching, explicitní Party/Relationship/Counterparty mapping a reference preservation; nevychází z pravidla „1 legacy row = 1 Party“.

### B. Business cíl

Poskytnout v rámci jednoho tenantu **jednu sdílenou a dlouhodobě stabilní identitní vrstvu pro osoby a organizace**, aby CRM, Commerce, Finance, Tickets a další OntOS moduly nemusely vytvářet vlastní canonical kopie stejných reálných subjektů.

Party Registry musí současně zajistit, že:

- identity subjektu zůstane oddělená od jeho business rolí,
- identity subjektu zůstane oddělená od authentication/authorization actor identity,
- external evidence nebude zaměněna za canonical ownership,
- mutable current Party facts nebudou zaměněny za historical truth konkrétního dokumentu,
- matching omezí vznik duplicit bez automatického hádání,
- confirmed duplicates lze bezpečně mergovat bez rozbití referencí,
- chybné identity assertions lze opravovat s provenance,
- business modules budou sdílet Party/Counterparty references místo paralelních identity masters,
- legacy data lze převést na cílový ownership model bez ztráty reference integrity.

### C. Aktéři

- **Party Registry** — Foundational Module a System of Record pro tenant-scoped Party identity, Official Identifiers, Contact Points, Party Relationships, Counterparties, Matching, Correction a Merge.
- **Party** — canonical tenant-scoped identita jednoho konkrétního reálného subjektu.
- **Party Candidate** — evidence o potenciálním reálném subjektu před rozhodnutím, zda se použije existující Party nebo vznikne nová.
- **Business / import / migration flow** — přináší Candidate nebo potřebuje Party/Counterparty použít; nevlastní alternativní canonical Party identity.
- **Party Matching** — rozhoduje `MATCHED | NO_MATCH | AMBIGUOUS` podle explicitních Match Rules.
- **Identity Reviewer** — autorizovaná business role pro explicitní resolution ambiguity/duplicate candidate případů.
- **Official Identifier** — typed identity fact vydaný/uznávaný odpovídající autoritou nebo namespace.
- **Contact Point** — EMAIL, PHONE nebo ADDRESS pro kontaktování Party; sám neprokazuje identity ani authority.
- **Party Relationship** — provenance-backed real-world relationship mezi dvěma Party; není permission grant.
- **Managed Legal Entity** — tenantem spravovaná accounting/operating company vlastněná odpovídajícím organization domainem.
- **Counterparty** — durable commercial/contractual context jedné Party vůči jedné managed Legal Entity.
- **Counterparty Role** — temporal business role `CUSTOMER` nebo `SUPPLIER` v konkrétním Counterparty contextu.
- **Principal / Auth domain** — samostatný actor/authentication/authorization concept; není definován Party ani Counterparty rolí.
- **External Data Source / Connector boundary** — dodává evidence a vlastní provider-specific mappings; nevlastní canonical Party state.
- **Core Search** — vlastní fyzický search index/projection, obecný query mechanismus a standardní authorization gate.
- **Historical business consumer/document** — vlastní svůj historical snapshot tam, kde potřebuje neměnnou transakční pravdu.

### D. Scope

Do `P0_PARTY_REGISTRY` patří:

#### Party identity

- tenant-scoped canonical Party,
- stabilní Party reference,
- Party Types `PERSON`, `ORGANIZATION`, `UNRESOLVED`,
- Party Candidate a create eligibility,
- Party Read,
- Party-owned Update/enrichment,
- Party Archive/Unarchive,
- hranice enrichment vs Correction vs Merge.

#### Official Identifiers

- Party-owned Official Identifiers,
- V1 Types `ICO` a `CZ_DIC`,
- type-specific normalization, validity, applicability, collision scope a provenance,
- Add/Update/Remove lifecycle,
- history preservation,
- boundary vůči provider-specific IDs.

#### Contact Points

- `EMAIL`, `PHONE`, `ADDRESS`,
- type-specific normalization/validation,
- multiple current values,
- preference, verification a provenance semantics,
- Contact Point Add/Update/Remove lifecycle,
- ADDRESS purposes `REGISTERED`, `BILLING`, `DELIVERY`, `CORRESPONDENCE`,
- boundary vůči Principal credentials a historical document snapshots.

#### Party Relationships

- provenance-backed, temporal Party ↔ Party relationships,
- V1 production types `CONTACT_PERSON_OF` a omezený Party-level `EMPLOYEE_OF`,
- Create/Read/Update/End semantics,
- explicitní oddělení od authorization, Counterparty Roles a plného employee lifecycle.

#### Counterparty

- durable Party + managed Legal Entity context,
- uniqueness této dvojice,
- provenance-backed commercial/contractual create threshold,
- current i historical role periods,
- V1 Roles `CUSTOMER`, `SUPPLIER`,
- Counterparty bez current role,
- absence samostatného Counterparty archive/end lifecycle ve V1,
- boundary vůči Principal authorization a module-owned business profiles.

#### Matching / ambiguity

- tenant-scoped Party Matching,
- `MATCHED`, `NO_MATCH`, `AMBIGUOUS`,
- authoritative vs weak signal semantics,
- Duplicate Candidate review lifecycle,
- explicitní Identity Reviewer resolution,
- versioned/explainable Match Rules.

#### Merge / correction

- confirmed same-tenant Party Merge,
- canonical survivor selection,
- aliases/redirects,
- reference preservation,
- identity-fact consolidation podle owner-specific lifecycle/provenance rules,
- Party Correction pro confirmed wrong identity assertions,
- correction reason/evidence/provenance.

#### External evidence

- fact-specific external evidence authority,
- V1 ARES lookup/apply use-case,
- provenance/freshness semantics,
- conflict handling,
- boundary provider/connector → Party Registry canonical decision.

#### Search

- Party Search business semantics,
- Counterparty Search business semantics,
- Party searchable V1 fields,
- archive/merge result semantics,
- legal-entity-scoped Counterparty Search,
- boundary Party Registry domain semantics vs Core physical search.

#### Migration

- legacy CRM customer/contact identity migration,
- matching/deduplication,
- customer/contact → Party mapping,
- evidenced contact → Party Relationship mapping,
- evidenced customer semantics → Counterparty/CUSTOMER mapping,
- legacy ID/reference preservation,
- deterministic/restartable migration business semantics,
- cutover na Party Registry jako jediného canonical ownera shared Party identity.

### E. Mimo scope

`P0_PARTY_REGISTRY` neřeší:

- login, credentials, sessions nebo authentication provider lifecycle,
- Principal creation/lifecycle jako Party side-effect,
- Principal permissions, RBAC nebo SpiceDB authorization semantics,
- Principal → Counterparty B2B authority jako implicitní důsledek Party/Relationship/Counterparty Role,
- employee HR lifecycle, pracovní smlouvy, pozice, payroll nebo interní org assignment,
- managed Legal Entity lifecycle a interní managed organization structure,
- automatické mirrorování managed Legal Entity na ORGANIZATION Party,
- CRM pipeline, lead/opportunity workflow nebo CRM profile jako canonical Party data,
- Commerce customer account/profile jako canonical Party data,
- Procurement/Finance vendor workflow, bank/tax profile nebo operational status jako Party data,
- order, invoice, contract, ticket nebo shipment lifecycle samotný,
- historical document snapshot ownership consuming domainů,
- globální mutable Party identity napříč tenanty,
- cross-tenant identity merge/correlation jako V1 Party Registry behavior,
- fyzický Core Search index/query implementation,
- vlastní Party-specific authorization stack,
- provider transport/retry/webhook internals,
- provider-specific external IDs jako Party Official Identifiers bez skutečné identifier semantics,
- tabulky, DTO, API endpoints nebo persistence design,
- konkrétní UI komponenty/layout pro Party/Counterparty/Principal,
- standardní V1 UNMERGE nebo detailní Merge Recovery capability,
- SUPPLIER migration z legacy CRM v první migration scope,
- budoucí Identifier/Relationship/Counterparty Role/External Provider Types bez samostatného discovery.

### F. Business pravidla

#### 1. Ownership a tenant boundary

1. `party.registry` je Foundational Module a canonical System of Record pro tenant-scoped Party identity a Party Registry-owned business facts.
2. Party identity je canonical **v rámci jednoho tenantu**.
3. Stejný real-world subjekt v jiném tenantu není automaticky tatáž canonical Party.
4. Cross-tenant podobnost nesmí vytvořit jednu mutable globální Party identity.
5. Business moduly musí shared identity referencovat; nesmějí si vytvářet vlastní alternativní canonical person/organization identity.
6. Consumer module může vlastnit svůj CRM/Commerce/Finance/Ticket profile nebo workflow, ale ne canonical Party identity.
7. Party Registry ownership se nepřenáší na consuming module, external provider, Connector Registry, Core Search ani historical document.

#### 2. Party, Counterparty, Principal a Legal Entity se nesmějí zaměňovat

8. Party odpovídá na „Kdo je tento reálný subjekt?“.
9. Counterparty odpovídá na „Jaký durable commercial/contractual context má tato Party vůči této konkrétní managed Legal Entity?“.
10. Counterparty Role odpovídá na „Jakou business roli má nebo měla v tomto contextu?“.
11. Principal odpovídá na systémového aktéra pro authentication, authorization, invocation a audit.
12. Managed Legal Entity je tenantem spravovaná accounting/operating company a není automaticky ORGANIZATION Party.
13. Party není Customer nebo Supplier.
14. Customer/Supplier nejsou Party Types.
15. Party Relationship není Counterparty Role.
16. Party Relationship ani Counterparty Role nejsou authorization grant.
17. Vznik Party nesmí automaticky vytvořit Principal, Counterparty, Customer/Supplier role ani module-owned profile.
18. Pokud user-facing experience Party, Counterparty a Principal prezentuje, jejich semantic meaning musí zůstat rozlišitelný; konkrétní vizuální treatment je UX rozhodnutí mimo tento domain contract.

#### 3. Party Candidate a Create

19. Business, import, migration nebo integration flow může iniciovat Party Candidate, pokud potřebuje evidovat konkrétní reálný subjekt.
20. Initiating flow nesmí obejít Party Registry a sám prohlásit nový source record za novou canonical Party.
21. Party Candidate není Party a nemá canonical Party ID.
22. Source Record Reference nebo provider-specific ID není samo Party identity ani důkaz nové Party.
23. Nová Party může vzniknout pouze pokud Candidate představuje jeden konkrétní real-world subjekt, splní business minimum a matching bezpečně dovolí create.
24. `MATCHED` znamená reuse existující Party a blokuje duplicate create.
25. `NO_MATCH` dovoluje pokračovat v create eligibility, ale nenahrazuje business minimum Candidate.
26. `AMBIGUOUS` blokuje automatický create.
27. Matching unavailable/failure nesmí být vydáváno za `NO_MATCH`.
28. Úspěšný create vytvoří jednu stabilní tenant-scoped Party identity.
29. V1 Party Types jsou `PERSON`, `ORGANIZATION`, `UNRESOLVED`.
30. `UNRESOLVED` je canonical Party jednoho konkrétního subjektu s dosud bezpečně nerozhodnutým Party Type.
31. Sparse PERSON nebo ORGANIZATION zůstává PERSON/ORGANIZATION, pokud je type bezpečně známý.
32. `UNRESOLVED → PERSON/ORGANIZATION` je enrichment, pokud předchozí stav poctivě znamenal neznalost typu.
33. Confirmed wrong `PERSON ↔ ORGANIZATION` je Party Correction.

#### 4. Party lifecycle

34. Party má stabilní identity/reference nezávisle na module-specific business roles.
35. Party Update smí měnit pouze explicitní Party-owned facts stejného reálného subjektu.
36. Specialized facts s vlastním lifecycle — Official Identifier, Contact Point, Party Relationship, Counterparty Role — nesmějí být obcházeny obecným Party Update.
37. Party Archive není delete a nemaže identity ani historické reference.
38. Archived Party zůstává canonical a čitelná pro historii.
39. Archived Party není standardně nabízena pro nové business selections/operations.
40. Archive automaticky neukončuje Relationships, Counterparty Roles ani module-owned profiles.
41. Unarchive obnovuje stejnou Party identity a vyžaduje identity/duplicate safety check.
42. Merged alias není archived Party state.

#### 5. Official Identifiers

43. Official Identifier je Party-owned typed business identity fact; není interní Party ID ani provider-specific record ID.
44. V1 supported Identifier Types jsou `ICO` a `CZ_DIC`.
45. V1 nemá generic persisted `OTHER` Identifier Type.
46. Identifier Type vlastní normalization, validation, applicability, namespace/jurisdiction, validity, collision a provenance semantics.
47. Formální validity, provenance a authoritative verification jsou odlišné vlastnosti.
48. Identifier nemusí být vždy authoritative-verified už při Add, pokud to konkrétní Type/use-case nevyžaduje.
49. Matching authority Identifieru určuje `MATCH_RULES`.
50. Collision relevantního current Identifieru mezi dvěma Party nesmí vytvořit druhou conflicting canonical truth ani automatický Merge.
51. Re-add stejného canonical Identifier factu téže Party nesmí vytvořit duplicate.
52. Legitimate replacement Identifieru je `end old + add new`; historical assertion se zachovává.
53. Confirmed wrong value nebo wrong Party assignment používá Party Correction.
54. Remove ukončuje active use a zachovává potřebnou identity history.

#### 6. Contact Points

55. V1 Contact Point Types jsou `EMAIL`, `PHONE`, `ADDRESS`.
56. Contact Point sám neprokazuje Party identity ani authority.
57. Stejný EMAIL, PHONE nebo ADDRESS může legitimně existovat u více Party podle type semantics.
58. Shared Contact Point není uniqueness constraint Party.
59. EMAIL používá conservative provider-neutral normalization; `+tag` se zachovává jako canonical value, mimo jiné zejména pro testovací scénáře.
60. PHONE vyžaduje bezpečně známý dialing/country context; systém nesmí zemi pouze hádat.
61. ADDRESS je internationally usable structured Party Contact Point s povinným country významem.
62. V1 ADDRESS purposes jsou `REGISTERED`, `BILLING`, `DELIVERY`, `CORRESPONDENCE`.
63. Jedna ADDRESS může mít více kompatibilních purposes.
64. `REGISTERED` má vlastní authority/provenance a registry/jurisdiction semantics.
65. `BILLING`, `DELIVERY`, `CORRESPONDENCE` jsou Party-level pouze pokud jde o reusable shared Party truth; context-specific preference vlastní příslušný business context.
66. EMAIL/PHONE mohou mít nejvýše jeden current preferred Party-level Contact Point ve svém scope; preferred není povinný.
67. ADDRESS preference je scoped podle jednotlivého purpose.
68. Stejný current canonical Contact Point téže Party se ADD neduplikuje.
69. Legitimate new Contact value v čase je `end old + add new`, nikoli silent value overwrite.
70. Originally wrong Contact Point používá explicitní Contact Point correction semantics, ne Party identity Correction.
71. Standardní Contact Point Remove je soft lifecycle end, ne hard-delete historie.
72. Historical business document vlastní svůj snapshot a pozdější Contact Point změna jej nepřepisuje.

#### 7. Party Relationships

73. Party Relationship je tenant-scoped provenance-backed real-world relationship mezi dvěma Party.
74. Party Relationship není permission grant ani Counterparty Role.
75. V1 production Party Relationship Types jsou `CONTACT_PERSON_OF` a omezený Party-level `EMPLOYEE_OF`.
76. `CONTACT_PERSON_OF` je PERSON → ORGANIZATION business contact relationship; může být many-to-many.
77. `EMPLOYEE_OF` smí reprezentovat pouze úzký Party-level real-world relationship a nesmí duplikovat full employee/HR lifecycle.
78. `BRANCH_OF` ani generic persisted `OTHER` nejsou V1 production relationship types.
79. Relationship provenance je zachována a temporal dates se nevymýšlejí, pokud nejsou známé.
80. Ukončení Relationshipu nemaže ani automaticky nearchivuje endpoint Parties.
81. Změna endpointu nebo business meaning se nemá maskovat jako běžný UPDATE; používá se nový lifecycle fact nebo correction podle reality.

#### 8. Counterparty a Roles

82. Counterparty je durable canonical commercial/contractual context jedné Party vůči jedné managed Legal Entity.
83. Pro stejnou Party + managed Legal Entity existuje nejvýše jeden canonical Counterparty context.
84. Pouhá existence nebo znalost Party Counterparty nezakládá.
85. Counterparty vzniká pouze z provenance-backed evidence skutečného commercial/contractual relationshipu vůči konkrétní managed Legal Entity.
86. Counterparty může odkazovat na PERSON nebo ORGANIZATION; `UNRESOLVED` není univerzálně zakázaná, pokud je concrete subject a commercial context bezpečně doložený.
87. V1 Counterparty Role Types jsou `CUSTOMER` a `SUPPLIER`.
88. `BUSINESS_PARTNER` není V1 production role ani fallback pro Counterparty bez current role.
89. Jedna Counterparty může mít CUSTOMER i SUPPLIER současně.
90. Role mají vlastní provenance-backed temporal lifecycle.
91. Businessově ekvivalentní overlapping periods stejné role nesmějí vytvořit duplicate canonical truth.
92. CUSTOMER je MLE-scoped sell-side relationship a může existovat před completed transaction pouze při dostatečně silné business evidence; lead/prospect/opportunity nebo non-binding quote nestačí.
93. SUPPLIER analogicky reprezentuje potvrzený MLE-scoped buy-side relationship.
94. Inactivity, absence orders nebo CRM inactivity sama role neukončuje.
95. Counterparty může existovat s nulou current roles.
96. Ending last role Counterparty nearchivuje, nemaže ani neukončuje.
97. V1 Counterparty nemá vlastní explicitní archive/end lifecycle.
98. Pozdější nový role period pro stejnou Party + Legal Entity používá stejnou durable Counterparty.
99. Counterparty ani Role sama nevytváří Principal permission.

#### 9. Party Matching a Duplicate Candidate

100. Party Matching je tenant-scoped.
101. Matching outcomes jsou `MATCHED`, `NO_MATCH`, `AMBIGUOUS`.
102. Automatic `MATCHED` smí vzniknout pouze přes explicitně bezpečnou authoritative Match Rule.
103. Weak signals samy ani kombinovaně nesmějí vytvořit automatic `MATCHED` bez schválené authoritative rule.
104. Relevantní candidate bez bezpečného match vede na `AMBIGUOUS`, i pokud je candidate pouze jeden.
105. Authoritative conflict vždy vede na `AMBIGUOUS`.
106. Weak evidence nebo numeric score nesmí authoritative conflict automaticky převážit.
107. Žádný relevantní candidate vede na `NO_MATCH`.
108. Matching nesmí náhodně vybrat jednoho z více plausibilních candidates.
109. Matching nevytváří, nemění, nemerguje ani neopravuje canonical Party.
110. Duplicate Candidate je explicitní identity review case, nikoli Party Type nebo Merge.
111. V1 final Duplicate Candidate outcomes jsou `MATCH_EXISTING` a `CREATE_NEW`; při nedostatečné evidence case zůstává OPEN.
112. Final resolution provádí authorized Identity Reviewer.
113. Resolved decision zůstává historical; materially new evidence může vytvořit nový linked case.
114. Pokud review odhalí možné duplication dvou existing canonical Parties, pokračuje samostatný Party Merge.

#### 10. Merge

115. Party Merge je dovolen pouze pro confirmed same-tenant Party reprezentující stejný real-world subject.
116. Merge vyžaduje explicitní rozhodnutí, dostatečnou evidence/provenance a identifiable authorized actor/approved flow.
117. Neexistuje univerzální mandatory four-eyes rule; konkrétní policy ji může vyžadovat.
118. Unresolved authoritative identity conflict Merge blokuje.
119. Merge má právě jednu canonical survivor Party.
120. Survivor selection používá hierarchy: identity safety/conflicts → authoritative evidence/provenance quality → reference stability → lifecycle → data completeness → deterministic age/tie-break.
121. Lower criterion nesmí obejít blocking higher-level identity conflict.
122. Merge je identity consolidation, ne blind record overwrite.
123. Facts se konsolidují podle vlastní lifecycle/provenance/conflict semantics.
124. Absorbed Party IDs se stanou non-mutable aliases/redirects na survivor; nejsou archived state.
125. Absorbed IDs nesmějí být hard-deleted tak, že přestanou fungovat historical references.
126. New writes používají canonical survivor.
127. Alias chain musí vždy resolvovat final survivor a nesmí obsahovat cycle.
128. Historical business snapshots zůstávají beze změny.
129. Physical downstream reference rewrite je optional optimization, ne podmínka canonical integrity.
130. V1 nemá standardní UNMERGE; wrong merge vyžaduje samostatnou future Merge Recovery capability.

#### 11. Party Correction

131. Party Correction opravuje confirmed wrong identity assertion jedné existing canonical Party, pokud stále jde o stejný real-world subject.
132. Correction není enrichment, legitimate lifecycle change ani Merge.
133. Correction musí zachovat stable Party ID/reference.
134. Confirmed wrong Party Type, wrong Official Identifier assignment/value a podporovaný Party-owned name fact používají correction semantics.
135. Correction vyžaduje original assertion, resulting correction, controlled reason, evidence/provenance a identifiable actor/decision flow.
136. V1 correction reason catalog zahrnuje `WRONG_PARTY_TYPE`, `WRONG_PARTY_ASSIGNMENT`, `WRONG_IDENTITY_VALUE`; generic `OTHER` se nepoužívá.
137. Corrected old assertion zůstává historical, ale nesmí být prezentována jako current identity truth.
138. Historical business snapshots se Correction nepřepisují.
139. Multiple corrections se appendují a nesmějí přepsat předchozí correction history.

#### 12. External evidence a ARES

140. External provider dodává evidence; canonical Party state rozhoduje Party Registry.
141. Provider není automaticky System of Record celé Party identity.
142. Authority se posuzuje fact-specific, ne globálně podle provider name.
143. Provider-specific record ID zůstává connector/integration mappingem, ne Official Identifierem automaticky.
144. External lookup sám Party nevytváří, nemění, nemerguje ani neopravuje.
145. V1 explicitní Party External Data provider/use-case je ARES.
146. V1 ARES lookup je exact lookup podle validního českého IČO.
147. ARES evidence minimálně pokrývá IČO, official/registered name a registered address, pokud provider data poskytne.
148. ARES lookup outcomes rozlišují `FOUND`, `NOT_FOUND`, `INVALID_INPUT`, `SOURCE_UNAVAILABLE`.
149. ARES Apply vyhodnocuje facts samostatně a rozlišuje `APPLIED_ENRICHMENT`, `NO_CHANGE`, `NEEDS_CONFIRMATION`, `CORRECTION_CANDIDATE`.
150. External conflict nesmí blind overwrite current canonical fact.
151. Suspected wrong canonical fact může vytvořit correction candidate, ale External Data Apply samo Correction neprovádí.
152. External evidence před vznikem Party může obohatit Party Candidate, ale musí pokračovat přes Matching/Create.
153. Freshness je transparentní a fact/source/use-case specific; Party Registry nemá jeden univerzální cross-provider TTL.
154. Nedostupnost providera sama nemaže, nearchivuje ani nezneplatňuje canonical Party state.

#### 13. Search

155. Party Search hledá již známé Party; není Party Matching.
156. V1 Party Search je tenant-scoped.
157. V1 searchable Party fields jsou jméno/název, active Official Identifier, active EMAIL a active PHONE.
158. ADDRESS není general V1 Party Search field.
159. Shared EMAIL/PHONE může legitimně vrátit více Party; search result není identity certainty.
160. Archived Party jsou defaultně skryté a lze je explicitně zahrnout; nalezení Archived Party ji neaktivuje.
161. Merged alias se ve výsledku resolvuje na canonical survivor.
162. Counterparty Search je ve V1 vždy scoped na právě jednu managed Legal Entity.
163. Counterparty Search bez role filtru zahrnuje i Counterparties s nulou current roles.
164. Volitelné current role filtry jsou CUSTOMER a SUPPLIER.
165. Historical role filtering ani tenant-wide Counterparty Search přes všechny Legal Entities nejsou V1.
166. Party Registry vlastní business search semantics/descriptors a lifecycle meaning.
167. Core Search vlastní physical index/projection, query mechanismus a standardní authorization gate.
168. Search projection je derived read model a nesmí se stát canonical Party/Counterparty truth.

#### 14. Migration

169. Legacy CRM customer/contact data jsou migration evidence, nikoli target canonical model.
170. Migration nesmí předpokládat `1 legacy row = 1 Party`.
171. Každá relevantní candidate identity prochází tenant-scoped Matching.
172. `AMBIGUOUS` migration case nesmí hádat a zastaví se do explicitního review.
173. Customer-like organization evidence se mapuje na existing/new ORGANIZATION nebo UNRESOLVED Party podle canonical Matching/Create rules.
174. Contact-like person evidence se mapuje na existing/new PERSON nebo UNRESOLVED Party podle canonical rules.
175. Legacy contact → customer link se nesmí zachovat jako ownership osoby; doložený business význam se mapuje na Party Relationship.
176. Legacy customer semantics se mapují na Counterparty/CUSTOMER pouze pokud je bezpečně známá managed Legal Entity a evidence skutečně potvrzuje CUSTOMER meaning.
177. Prospect/lead/uncertain customer semantics samy CUSTOMER role nevytvářejí.
178. Legacy technical IDs/xrefs se zachovávají jako migration/reference mappings, ne Official Identifiers.
179. Migration mapping může být many-to-one po Matching/Merge.
180. Historical business snapshots se migration nepřepisují current Party state.
181. Migration musí na business úrovni být deterministická a restartable/idempotentní tak, aby opakované zpracování nevytvářelo další canonical truth.
182. Po cutover zůstává Party Registry jediným canonical ownerem shared Party identity; dlouhodobá dual authority s legacy CRM není cílový stav.
183. V1 migration scope zahrnuje CUSTOMER semantics; SUPPLIER migration je mimo tento první scope a vyžaduje samostatné future discovery.

### G. Klíčové výjimky a hraniční situace

**ACME je zákazník jedné Legal Entity a dodavatel jiné** — ACME zůstává jedna ORGANIZATION Party. Existují dva samostatné Counterparty contexts podle managed Legal Entity a role se nepřenášejí mezi nimi.

**ACME je současně CUSTOMER i SUPPLIER jedné Legal Entity** — jedna Counterparty může mít oba current role periods. Nevzniká druhá Party ani druhá Counterparty.

**Counterparty ukončí poslední role** — Counterparty zůstává durable historical context s nulou current roles; ve V1 se nearchivuje ani nekončí.

**Jan je business contact ACME a má login** — Janova PERSON Party, `CONTACT_PERSON_OF` relationship a Principal/auth identity jsou tři různé concepts. Relationship ani existence Party nevytváří login nebo permission.

**Stejný reálný subjekt existuje v jiném tenantu** — tenant B může mít vlastní Party stejné ACME. Party z tenant A se v tenant B automaticky nereuse.

**Candidate má pouze stejné jméno jako existující Party** — weak similarity sama nesmí auto-match. Pokud je candidate relevantní, ale evidence není dostatečná, outcome je `AMBIGUOUS`.

**Authoritative evidence si odporuje** — Matching musí vrátit `AMBIGUOUS`; numeric score nebo weak signals konflikt nepřeváží.

**Candidate je konkrétní subjekt, ale nevíme PERSON vs ORGANIZATION** — může vzniknout `UNRESOLVED`, pokud splní create minimum a matching dovolí create.

**Pouhý importní řádek nebo provider ID** — není automaticky Party Candidate splňující create minimum a nikdy sám neznamená novou Party.

**Stejný EMAIL nebo PHONE u více Party** — Contact Point může být shared. Search může vrátit více výsledků; Matching z toho nesmí automaticky udělat identity truth.

**Managed Legal Entity je stejný reálný subjekt, který někdo chce použít jako Party** — Party Registry nesmí vytvořit mirror Party implicitně. Potřebný cross-domain identity/link use-case vyžaduje explicitní rule mimo běžný Party Create.

**Party je archived** — zůstává čitelná a historické references fungují, ale není standardně nabízena pro nové selections. Archive samo neukončí Relationships ani Counterparty Roles.

**Dvě Party jsou potvrzené duplicate** — Matching je neslučuje. Merge vybere survivor, zachová aliases/redirects a old references dál resolvují canonical survivor.

**Wrong merge** — standardní Party Correction není UNMERGE. Recovery je samostatný future use-case; pre-merge identity history/provenance se proto musí zachovat.

**Party měla špatný IČO** — pokud je confirmed wrong canonical identity assertion, řeší se Party Correction; pokud starý Identifier byl legitimně platný a později nahrazen, jde o lifecycle end + new Add.

**ARES vrátí jiný fact než canonical Party** — External Data Apply nesmí blind overwrite. Rozdíl může znamenat stale data, legitimate change, wrong target nebo correction candidate a musí být vyhodnocen fact-specific.

**Historical faktura obsahuje starou adresu** — změna current Party ADDRESS ani Merge nesmí přepsat historical document snapshot.

**Dva legacy CRM customer records reprezentují stejnou ACME** — migration může oba source IDs mapovat many-to-one na jednu Party. Neplatí 1 row = 1 Party.

**Legacy customer je pouze prospect** — Party identity lze podle evidence migrovat, ale CUSTOMER Counterparty Role nevzniká pouze kvůli názvu legacy entity `customer`.

### H. Akceptační kritéria

- Party Registry je canonical tenant-scoped owner shared Party identity a potvrzených Party Registry-owned facts.
- Party, Counterparty, Counterparty Role, Principal a managed Legal Entity mají odlišný business význam a nesmějí být zaměňovány.
- Consumer/import/migration flows mohou iniciovat Candidate, ale canonical Party Create/Match invariants vlastní Party Registry.
- V1 Party Types jsou PERSON, ORGANIZATION, UNRESOLVED s potvrzeným významem UNRESOLVED.
- Party lifecycle zachovává stabilní identity/reference při enrichmentu, archive/unarchive, correction i merge resolution.
- Official Identifiers mají typed lifecycle; V1 `ICO`, `CZ_DIC`; provider IDs nejsou Official Identifiers.
- Contact Points jsou EMAIL, PHONE, ADDRESS; nejsou identity keys ani credentials a historical documents vlastní své snapshots.
- ADDRESS podporuje REGISTERED, BILLING, DELIVERY, CORRESPONDENCE podle potvrzených Party-level/context boundaries.
- Party Relationships jsou provenance-backed, temporal, oddělené od authorization; V1 production types CONTACT_PERSON_OF a narrow EMPLOYEE_OF.
- Pro jednu Party + managed Legal Entity existuje nejvýše jedna durable Counterparty.
- V1 Counterparty Roles jsou CUSTOMER a SUPPLIER; jedna Counterparty může mít obě a může existovat s nulou current roles.
- V1 Counterparty nemá vlastní archive/end lifecycle.
- Party Matching vrací MATCHED/NO_MATCH/AMBIGUOUS a automatic MATCHED používá pouze explicitně bezpečné authoritative Match Rules.
- Weak evidence sama automaticky nematchuje a authoritative conflict vede na AMBIGUOUS.
- Duplicate Candidate uncertainty se řeší explicitním review, ne náhodným výběrem.
- Confirmed duplicate Party se řeší Merge, ne Matching nebo Correction.
- Merge zachová jednu survivor Party, aliases/redirects, reference integrity a historical snapshots.
- Party Correction explicitně opravuje confirmed wrong identity assertions se zachovanou reason/evidence/provenance.
- External evidence nikdy sama nepřebírá Party ownership; canonical apply je fact-specific Party Registry decision.
- V1 ARES lookup/apply respektuje read-only evidence → explicitní domain decision boundary.
- Party Search a Counterparty Search nejsou Matching; physical index/query a standard authorization vlastní Core Search.
- Party Search V1 hledá name, active Official Identifier, active EMAIL a active PHONE; archived jsou defaultně skryté; merged alias resolvuje survivor.
- Counterparty Search V1 vždy vyžaduje jednu managed Legal Entity a může filtrovat current CUSTOMER/SUPPLIER.
- Legacy CRM migration neprovádí 1:1 row copy; používá Matching, explicitní relationship/counterparty mapping a reference preservation.
- Po migration cutover není legacy CRM paralelní canonical owner shared Party identity.
- Exact UI layout není součástí domain spec, ale user-facing model nesmí vizuálně nebo terminologicky prezentovat Party, Counterparty a Principal jako tentýž concept.

### I. BDD scénáře v Gherkinu

```gherkin
Feature: Tenant-scoped Party Registry

  Rule: Party Registry poskytuje jednu shared Party identity v rámci tenantu

    Scenario: CRM a Commerce pracují se stejnou ACME
      Given tenant již má canonical ORGANIZATION Party ACME
      And CRM potřebuje ACME použít ve svém workflow
      And Commerce potřebuje ACME použít ve svém workflow
      When oba moduly pracují s ACME
      Then oba musí používat stejnou canonical Party reference v tomto tenantu
      And každý modul si může držet pouze svůj vlastní business context
      And nesmí vzniknout druhá canonical ACME pouze kvůli jinému modulu

  Rule: Party, Counterparty a Principal mají odlišný význam

    Scenario: Jan je contact Party a zároveň má login
      Given Jan existuje jako PERSON Party
      And Jan je CONTACT_PERSON_OF organizace ACME
      And Jan má také Principal pro přístup do OntOS
      When jsou tyto facts prezentovány nebo používány
      Then PERSON Party reprezentuje Jana jako real-world subject
      And Party Relationship reprezentuje jeho vztah k ACME
      And Principal reprezentuje systémového aktéra
      And žádný z těchto facts nesmí implicitně nahrazovat jiný

  Rule: Consumer flow může iniciovat Candidate, ale Party Registry rozhoduje canonical create

    Scenario: Commerce potká dosud neznámou organizaci
      Given Commerce vytvoří Party Candidate s dostupnou evidence
      When Party Matching vrátí NO_MATCH
      And Candidate splňuje Party Create business minimum
      Then Party Registry může vytvořit jednu novou canonical Party
      And Commerce nesmí vytvořit vlastní alternativní canonical organization identity

    Scenario: Candidate odpovídá existující Party
      Given business flow přinese Party Candidate
      When Party Matching vrátí MATCHED na Party A
      Then nová Party nesmí vzniknout
      And flow musí reuse Party A

    Scenario: Candidate je ambiguous
      Given Party Candidate má relevantní, ale nejednoznačnou identity evidence
      When Party Matching vrátí AMBIGUOUS
      Then automatic Party Create nesmí pokračovat
      And případ musí pokračovat do explicitního identity review

  Rule: UNRESOLVED je konkrétní Party s neznámým typem

    Scenario: Konkrétní subjekt je známý, ale není bezpečně znám PERSON vs ORGANIZATION
      Given Candidate bezpečně reprezentuje jeden konkrétní real-world subject
      And Matching dovolí create
      But evidence nestačí pro PERSON ani ORGANIZATION
      When Party vznikne
      Then Party může mít Type UNRESOLVED
      And pozdější bezpečné určení typu může být enrichment stejné Party

  Rule: Contact Point není identity proof

    Scenario: Dvě Party používají stejný EMAIL
      Given Party A používá EMAIL info@example.com
      And Party B legitimně používá stejný EMAIL
      When jsou jejich Contact Points evidovány nebo searchovány
      Then obě Party mohou EMAIL zachovat
      And shared EMAIL nesmí sám vytvořit MATCHED nebo Merge

  Rule: Party Relationship nedává permission

    Scenario: Jan je CONTACT_PERSON_OF ACME
      Given Jan má relationship CONTACT_PERSON_OF k ACME
      When se vyhodnocuje právo Jana jednat za ACME v systému
      Then relationship sám nesmí toto permission vytvořit
      And authorization musí vycházet ze samostatného Principal/authz modelu

  Rule: Counterparty je scoped k jedné managed Legal Entity

    Scenario: ACME má odlišné role vůči dvěma Legal Entities
      Given ACME existuje jako jedna canonical Party
      And Counterparty ACME vůči Legal Entity A má CUSTOMER role
      And Counterparty ACME vůči Legal Entity B má SUPPLIER role
      When jsou oba commercial contexts načteny
      Then ACME musí zůstat jedna Party
      And CUSTOMER a SUPPLIER role musí zůstat scoped ke svým Counterparties

    Scenario: Counterparty ukončí poslední current role
      Given Counterparty má poslední current CUSTOMER role
      When tato role legitimně skončí
      Then Counterparty musí zůstat durable canonical context
      And nesmí být automaticky archived nebo deleted

  Rule: Matching nejistotu neháda

    Scenario: Weak evidence ukazuje na jednu relevantní Party
      Given Candidate má pouze weak matching evidence k Party A
      And není splněná safe authoritative auto-match rule
      When proběhne Party Matching
      Then outcome nesmí být MATCHED
      And pokud Party A splňuje review relevance, outcome je AMBIGUOUS

    Scenario: Authoritative evidence si odporuje
      Given authoritative signal podporuje Party A
      And jiný authoritative signal podporuje Party B
      When proběhne Matching
      Then outcome musí být AMBIGUOUS
      And weak score nesmí conflict automaticky převážit

  Rule: Confirmed duplicates se mergují se zachováním reference integrity

    Scenario: Party B je potvrzená duplicita Party A
      Given A a B jsou same-tenant Party potvrzené jako stejný real-world subject
      And Merge decision bezpečně vybere A jako survivor
      When je Merge dokončen
      Then A musí zůstat canonical Party
      And B musí zůstat resolvovatelná jako alias nebo redirect na A
      And nové writes musí cílit na A
      And historical references na B nesmějí přestat fungovat

  Rule: Correction je odlišná od enrichmentu a merge

    Scenario: Confirmed Party Type byl od začátku chybný
      Given Party je evidována jako PERSON
      And evidence potvrzuje, že stejný real-world subject je ORGANIZATION
      When je chyba opravena
      Then musí být použita Party Correction
      And Party ID musí zůstat stejné
      And old assertion, reason a evidence musí zůstat dohledatelné

    Scenario: UNRESOLVED type byl pouze neznámý
      Given Party je UNRESOLVED kvůli skutečné dřívější nejistotě
      And nová evidence bezpečně určí ORGANIZATION
      When je Party zpřesněna
      Then změna je enrichment
      And nemá být vydávána za correction dříve chybného factu

  Rule: External evidence sama nepřepisuje canonical Party

    Scenario: ARES vrátí conflicting identity fact
      Given Party má current canonical identity fact A
      And ARES evidence uvádí conflicting value B
      When Party Registry vyhodnotí external evidence
      Then B nesmí blind overwrite A
      And outcome musí respektovat fact-specific enrichment confirmation nebo correction rules
      And ARES nesmí samo provést Merge ani Correction

  Rule: Search není Matching

    Scenario: Search podle shared PHONE vrátí více Party
      Given více Party legitimně používá stejné active PHONE
      When uživatel provede Party Search podle tohoto PHONE
      Then Search může vrátit více canonical Party výsledků
      And jejich pořadí nebo relevance nesmí být vydávána za identity MATCHED decision

    Scenario: Counterparty Search hledá zákazníky konkrétní Legal Entity
      Given managed Legal Entity A
      And více Counterparties různých Parties
      When user hledá current CUSTOMER Counterparties Legal Entity A
      Then výsledky musí být scoped pouze na A
      And nesmějí používat CUSTOMER role z jiné managed Legal Entity

  Rule: Historical business snapshots zůstávají vlastnictvím consuming domainu

    Scenario: Party změní adresu po vystavení faktury
      Given historical invoice obsahuje address snapshot A
      And Party později změní current ADDRESS na B
      When je historical invoice zobrazena
      Then musí stále obsahovat snapshot A
      And current Party state může obsahovat B

  Rule: Migration nepřekládá legacy rows jedna ku jedné

    Scenario: Dvě legacy CRM customer rows představují stejnou ACME
      Given legacy customer C-10 a C-94 reprezentují podle evidence stejný real-world subject
      When migration provede tenant-scoped Matching a identity resolution
      Then oba source records mohou mapovat na jednu canonical Party
      And jejich legacy references musí zůstat resolvovatelné
      And nesmějí vzniknout dvě Party pouze kvůli dvěma legacy rows

    Scenario: Legacy customer je pouze prospect
      Given legacy customer record reprezentuje známou Party
      But evidence nepotvrzuje CUSTOMER relationship ke konkrétní managed Legal Entity
      When identity migration proběhne
      Then Party může být migrována podle identity rules
      But CUSTOMER Counterparty Role nesmí vzniknout pouze podle legacy object name
```

### J. Explicitní hypotézy

Žádná hypotéza neblokuje GOLD handoff.

Explicitně mimo tento parent domain contract zůstává:

- konkrétní vizuální/UI pattern, kterým budou Party, Counterparty a Principal odlišeny; domain invariant vyžaduje pouze jejich nezaměnitelný význam,
- konkrétní databázové schema, API, DTO, event transport nebo persistence mechanismus,
- fyzická implementace Core Search indexu/query enginu,
- cross-tenant identity correlation nebo globální Party,
- standardní UNMERGE; případný Merge Recovery je samostatný future use-case,
- SUPPLIER migration v první legacy CRM migration scope,
- další Identifier Types, Relationship Types, Counterparty Roles nebo External Data providers bez samostatného domain discovery.

Parent `P0_PARTY_REGISTRY` tímto konsoliduje již potvrzené child GOLD contracts; nemění jejich ownership ani nepřidává skryté alternativní lifecycle cesty.

## Implementation fix

Závazná oprava pro realizaci:

- odstranit nebo opravit neplatný parent `#167 IDENTITIES_AND_ACCESS` — #167 je PR k Oxlintu, nikoli planning parent;
- řídit implementaci přes ADR-0018 a `app/docs/architecture/PARTY_REGISTRY.md` z #313;
- držet `Legal Entity`, `Party`, `Counterparty` a `Principal` jako čtyři odlišné typed Resources; žádné automatické mirrorování Legal Entity na ORGANIZATION Party;
- Party identity Actions autorizovat na Tenantovi, Counterparty Actions na konkrétní Legal Entity/Counterparty;
- Party Create udělat atomicky nad canonical Party Registry storem, ne jako `search → insert` přes eventual search index;
- sjednotit temporal/provenance semantics všech Party assertions;
- produkční Merge nepovolit bez consumer collision, reconciliation a wrong-merge recovery kontraktu;
- současné nelive CRM nahradit breaking změnou, nikoli stavět repository-only dual-write/migrační vrstvu.

V1 cutline: Party, ICO/CZ_DIC, EMAIL/PHONE/ADDRESS, Counterparty, CUSTOMER/SUPPLIER, exact matching, correction, search a přímý CRM cutover. Generic `OTHER`, `BUSINESS_PARTNER`, `BRANCH_OF`, fuzzy auto-match a production Merge jsou mimo V1.

Canonical fix: #313.
