# Nezávislé přezkoumání CCC_GRANT_DOMAIN_DENIAL_AUDIT

- **SHA:** `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`.
- **Verdikt:** `hold_masked_conditional` pro skutečný unmasked end-to-end projev. Úzký lokální post-admission nesoulad je staticky potvrzen. Žádný ID ani nový admitted finding tento worker nepřidělil.
- **Rozsah:** jeden residual #300 z continuation8, rozdělený na **5 rule cuts**: 4 staticky prověřené, 1 provider/admission mask. Nejde o 5 dokončených leaves; whole-leaf/runtime acceptance obě false.

## Přesný kontrakt a lokální cesta

[#300 Rule11](https://github.com/TechsioCZ/ontos/issues/300) výslovně říká: „Every success/denial records grantor, recipient, Counterparty, permission, scope, time, and safe reason/evidence.“ Čerstvé body/comments #262/#298/#300/#328 a PR618/872/883 mají start/end raw JSON v tomto adresáři; všech 16 párů je exact-JSON equal.

[Payload12–18](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/shared/actions/grant-counterparty-commerce-access.ts#L12-L18) připouští absent reason. [Catalog81–98](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/shared/domain/permission-catalog.ts#L81-L98) pro `counterparty.access.manage` stanoví `reasonRequired: true`. [Owner support99–105](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/actions/access-action-support.ts#L99-L105) vydá `CounterpartyAccessContractViolation(reason_required)`; [Grant40–74](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/actions/grant-counterparty-commerce-access.action.ts#L40-L74) kontroluje tento invariant před grant a audit capture.

[Core1885–1902](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L1885-L1902) vrátí typed domain error do skutečné [native transaction2014–2068](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L2014-L2068); success flush se neprovede a po rollbacku rejection persistence pokrývá pouze `ActionPermissionDenied`. Žádný business grant se necommitne.

## Protidůkazy a authority scope

Blanket tvrzení „grant denial nikdy nemá audit“ je **nesprávné**. Grant deklaruje [deniedAuditEvidence92–133](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/actions/grant-counterparty-commerce-access.action.ts#L92-L133); [rejectPermissionDenied576–643](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/repository.ts#L576-L643) persistuje authz denial. `reason_required` není tento error. [commitActionThenReject1909–1927](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L1909-L1927) je další reálná alternativa, kterou Grant v této fail větvi nepoužívá.

[ACTIONS51–60](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/docs/architecture/ACTIONS.md#L51-L60) a [87](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/docs/architecture/ACTIONS.md#L87-L87) záměrně vyžadují obecný domain-error rollback/no failed-handler audit. Toto není obecný Core bug; proti němu stojí samostatná scoped business-denial evidence povinnost #300. Žádná hierarchie „latest/body/code wins“ nebyla použita. Starší #300 business brief comment audit granted factu požaduje, ale denial povinnost explicitně neruší.

Outer HTTP mapuje typed `reason_required` na ineligible422, nepersistuje business denial audit. Shared logger loguje unexpected defects, ne tuto typed domain failure. Invocation receive záznam ani log není sémantický grant denial audit.

## Normální producer a maska: jednotné kritérium admission

Normální current authority state producer existuje: [dedicated trusted bootstrap47–85](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/actions/bootstrap-counterparty-access-administrator.action.ts#L47-L85) → native `begin_access_grant` → committed outbox → registered reconciliation worker → skutečný BusinessPermissionRelationshipMutation → [native ACTIVE finalization333–365](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/drizzle/20260921001000_access-routine-column-ambiguity/migration.sql#L333-L365) → [locked owner ACTIVE allow633–673](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/persistence/access-persistence.ts#L633-L673). [ContextAccess846–915](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/permissions/context-access.ts#L846-L915) má skutečný SpiceDB businessPermissions provider. Není to always-unavailable future stub.

Generated public GrantAction route je **ordinary supported operation producer**. Default HTTP má ovšem známou `ONT-AUD-0009` redemption mask před admission. Hledání `app/**/*.ts` nenašlo concrete nonHTTP Grant caller mimo registraci/manifest/export. Tato absence **neznamená**, že public route je budoucí či nepodporovaná, a samostatný nonHTTP caller není kategorickou podmínkou pro conditional-native admission.

Pokud root admituje stávající native guard vady pod podmínkou překonání **známé**0009 admission mask, tento úzký reason_required nesoulad může splnit **stejné** kritérium. Pokud vyžaduje nyní skutečně unmasked ordinary invocation, je nutné stejně podržet tento i analogické admin kandidáty. Tento worker neprokazuje unmasked invocation a žádné nahrazení redemption nepředpokládá. HOLD zde není vyvrácení lokálního kontraktového nesouladu.

## Dedup a limity

Canonical58 přečteny pro dedup:0009 maska,0010 staged invitation completion,0011 running rollback documentation a0016 claim authorization preflight jsou jiné projevy. Nový ID nepřidělen. Žádné produktové testy, setup, DB/provider/live calls, změny produktových souborů ani GitHub mutace. Celé flow není runtime acceptance. Výstup: `../ccc-denial-independent9.json`; přesné samostatné quotes: `bounded-code-evidence.json`; full13 qualified candidate: `candidate-qualified-full13.json`.
