# Portal native recovery — pokračování 9

Auditovaný SHA: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Pouze statická kontrola. Žádné produktové testy, provisioning, instalace, DB/provider volání ani změny produktu/GitHubu.

## Přesný přírůstek pokrytí

Prověřeny **3 přidělené residual groups v 6 explicitních řezech skutečných flow**. Nejde o 6 atomických business pravidel ani uzavření celých issues. Kanonických 58 records/715 coverage nebylo změněno. Dva níže uvedené závěry jsou **kandidáti bez ID, čekají na nezávislé připuštění**.

### 1. Lost native reserve odpověď: retained pair se sjednotí, journal nikoli

Production continuation nejprve volá preparation resolver, který čte exact subject a případně rezervuje/aktivuje binding s oddělenými stabilními purpose keys. Teprve potom registry dispatchuje required Core reserve krok. To je důležitý protidůkaz proti izolovanému helper závěru.

Native Core ale generuje vlastní `actionInvocationId` a ukládá Commerce `ownerInvocationId` jen jako samostatný HTTP idempotency key. Binding read vrací creation Action UUID jako `originalInvocationId`. Po ztracené odpovědi registry reserve consumer požaduje rovnost s Commerce ownerInvocationId; exact retained pair proto není připuštěn jako final SUCCEEDED journal outcome. Unknown operation už continuation jen reconciliuje, ne dispatchuje znovu. Nejde o duplicitní Core pair ani obecné selhání běžné success cesty.

Primární opora:
- [#338 revised contract](https://github.com/TechsioCZ/ontos/issues/338): „Different attempts for the same exact namespace-qualified subject/Tenant converge on the same retained Core pair.“ Fresh issue snapshot `gh-338-issue-start.json`.
- [production advancePass L407–459](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/enrollment/continuation/enrollment-continuation.ts#L407-L459).
- [exact preparation resolver L190–311](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/enrollment/orchestration/preparation-subject.ts#L190-L311).
- [Core native invocation insert L380–431](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/repository.ts#L380-L431), [generated UUID vs separate key L328–344](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/db/schema.ts#L328-L344).
- [reserve provenance L80–99](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/modules/actions/reserve-principal-binding.action.ts#L80-L99), [creation read L765–775](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/auth/external-identity/repository.ts#L765-L775).
- [consumer equality L801–806](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/enrollment/orchestration/owner-transition-driver.ts#L801-L806), [reconcile rejection L855–869](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/enrollment/orchestration/owner-transition-driver.ts#L855-L869).

### 2. Verify-email native settlement: typed channel není zúžen

Current mounted GET owner route používá skutečný native `PgClient`/Drizzle executor. Validní callback token je digest-backed a subject/email-bound. Consume flip, token delete a success audit jsou v jedné transakci. **Body typed failure při úspěšném rollbacku není tento problém.** Current DATABASE authority říká, že native settlement SqlError je defect a transaction owner jej musí zúžit do declared failure. Tento store má pouze `mapError`; service a HTTP také nesledují defect channel. Typed `CommercePortalAuthRecoveryUnavailable` proto z tohoto settlement cause nevznikne.

Závěr neříká, jaký final HTTP status/body vytvoří externí BFF framework, neříká, že nejistý COMMIT rollbackoval, ani že se token/emailVerified uložil. Tyto důsledky nejsou ověřeny.

Primární opora:
- [current DATABASE L39–41](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/docs/architecture/DATABASE.md#L39-L41): „Native SQL settlement failures use the defect channel; transaction owners narrow only SqlError to their declared failure and preserve all other defects.“
- [native configured database L40–57](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/portal-auth/persistence/portal-auth-database.ts#L40-L57).
- [consume native transaction L336–410](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/portal-auth/persistence/portal-auth-recovery-store.ts#L336-L410).
- [owner verifyEmail L421–478](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/api/portal-auth/provider/recovery/service.ts#L421-L478), [mounted handler L214–249](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/api/portal-auth/provider/recovery/http.ts#L214-L249).
- [declared problems L105–110](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/shared/portal-auth/recovery-api.ts#L105-L110).
- [existing native settlement test source L99–117](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/tests/unit/native-transaction.test.ts#L99-L117) pouze přečten, **nespuštěn**.

### 3. Deliberate verification reissue po ambiguous submission — bez nového kandidáta

Durable account correlation se zapíše při user insert a má partial unique index. Owner direct retry i reconciliation nejprve čtou exact correlation, nikoli email continuity. Reconciliation používá uložený current subject/email a potvrzuje existenci po reissue. Verification ledger odstraňuje starší tokeny stejného subjectu před novým send. Resend adapter posílá jednou bez automatického retry; accepted submission není inbox delivery.

Caller nepředává provider idempotencyKey a receipt neuchovává. To je explicitní limit, nikoli samo o sobě doložený zákaz deliberate same-subject owner token renewal. Nebyl prokázán skutečný accepted-but-response-lost provider průběh ani přesné author rozhodnutí zakazující tuto konkrétní owner reissue. Závěr není E2E guarantee.

Primární opora:
- [ADR-0022 L31–39](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/adr/0022-optional-provider-neutral-email-delivery.md#L31-L39).
- [native owner correlation/unique index L43–64](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/portal-auth/persistence/portal-auth-tables.ts#L43-L64).
- [direct replay L203–250](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/api/portal-auth/provider/account-create.ts#L203-L250), [reconciliation L23–70](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/portal-auth/persistence/portal-auth-account-creation-reconciliation.ts#L23-L70).
- [ledger replacement L241–269](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/portal-auth/persistence/portal-auth-recovery-store.ts#L241-L269).
- [one Resend submission L220–263](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/email-delivery/src/resend.ts#L220-L263).

## Zdroje a zbývající limity

Vlastní fresh body/comment snapshots #337–340 a vybraná PR872/970 metadata mají start/end observations v JSON package; porovnaná pole se během těchto vlastních odběrů nezměnila. Obě merge SHA jsou git ancestor pinned main. Parent/subissue metadata jsou start-only; #337 parent 404 není vymyšlený parent. Starší root snapshot je výslovně odlišen ve source records.

Zbývá: nezávislé připuštění obou kandidátů; přesný external BFF defect response; skutečná provider uncertain acceptance/concurrent renewal; native runtime/concurrency execution, která je nyní zakázána. Optional transport absent fail-closed path a budoucí #869 UI se neoznačují za vady. `whole_leaf_acceptance=false`, `runtime_acceptance=false`.

Strojový balík: `../portal-native-recovery-residual9.json`. Přesné sha/path/line/quote snapshots: `evidence-index.json` a `code/`. Konstanty změněné: žádné.
