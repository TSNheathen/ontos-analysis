# Nezávislé posouzení posledního aktivního Counterparty admina

Pinned main: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Jen statická kontrola. 5 přesných rule cuts prověřeno; 3 zbývající/překrývající se limity (runtime, provider admission, emergency/support scope). Bez whole-leaf/runtime acceptance.

## Závěr

Kandidát `CCC_LAST_ADMIN_INACTIVE_PRINCIPAL` má doložený **podmíněný statický rozdíl po admission**, ale finální admission verdict je **HOLD**, bez ID. Native producer/worker nejsou důkazem současného admitted customer self-revoke caller; stejný threshold jako denial review neumožňuje přijmout jen admin. `findings=[]`, full13 pod `held_candidates`. Viz `admission-challenge.json`. Nejde o incident default HTTP runtime: známý ONT-AUD-0009 brání současné default admission. Normální native cesta ale existuje, nikoli jen future mock.

- [#298 Rules4–5 a Acceptance](https://github.com/TechsioCZ/ontos/issues/298) říkají alespoň jednoho aktivního admina po customer změně a žádné administrative lockout. [#301 Rules9–10](https://github.com/TechsioCZ/ontos/issues/301) tutéž hranici zachovává. [#262 invariant8](https://github.com/TechsioCZ/ontos/issues/262) potvrzuje globální Counterparty invariant, nikoli coverage každého Storefrontu.
- Core kontext Principal zahrnuje person/integration/service/system job; [#300](https://github.com/TechsioCZ/ontos/issues/300) neomezuje existing recipient na human. Native grant kontroluje active eligibility, ne human kind (`code-evidence.json`, `core-principal-definition`, `native-grant-eligibility`).
- Core dovolí nonhuman `active→disabled`, human target odmítá. Aktualizuje status pouze Core Principal; CCC grant zůstává ACTIVE (`principal-disable-validation`, `principal-disable-provider`). Při disabled odmítá nový Core operation context (`inactive-operation-denial`).
- Native SQL guard předchází scope/identity/profile locks, ale **jiného admina** započte pouze přes lifecycle ACTIVE, bez eligibility. To dovolí self-revoke A, pokud zůstal pouze disabled B (`last-admin-native-guard`, `revoke-native-port`).
- `operation=grant/revoke` worker jde přímo reconciliation; inviter recheck a claim compensation se týkají jen invitation claim. Native finalization už activeAdmin nepřepočítá (`worker-nonclaim-branch`, `native-grant-saga`, `native-finalize-sql`).
- Výsledek `RECONCILIATION_REQUIRED` je schema-valid. Core při úspěchu flushuje audit/event/outbox/result a commitne; jakékoli selhání toho rollbackne a scénář nenastane (`revoke-result-accepted`, `core-runtime-commit`, `core-runtime-evidence-tx`). Úspěšný commit/projection není runtime ověřen.

## Přesné prameny

Raw fresh issues/comments a start/end comparison jsou v tomto adresáři. `normative-evidence.json` uchovává doslovné normativní výňatky, URL, updated_at a retrieval observation; `code-evidence.json` obsahuje přesný SHA/path/lines/quote+URL pro každý řez. PR618/872/883 jsou merge ancestors pinned main; delivery test claims nebyly převzaty jako naše testy.

Fresh relevant source end comparison nezjistil změnu bodies/comments ani PR metadata. Úplnost všech budoucích consumers, emergency capability ani deployment se netvrdí. Není navržena oprava ani API.

## Tenant lock a consistency challenge

Pořadí je grant commit → Core disable commit → customer revoke později, ne race. Tenant FOR UPDATE neodstraní již committed stav. Default HTTP admission0009 však zůstává maskou; žádný alternativní normální caller nebyl doložen nebo vymyšlen. Root rozhoduje jednotný admission threshold; při přísném actual-caller criterion držet oba kandidáty (admin i denial).
