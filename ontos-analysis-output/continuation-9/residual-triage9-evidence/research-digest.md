# Continuation 9 — numerické třídění residualů

Auditovaný kód: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Žádné produktové testy ani změny.

## Co je skutečně dokončeno

- Přesně **161/161 původních package residual records** bylo porovnáno s původním `/unresolved/N`; všech161 znění souhlasí. Jde o42 primární JSONy, ne161 defects.
- **105/105 částečných leaf slices** mají zachovanou unresolved formulaci a rozřešené odkazy na package records. Nejde o105 nečtených issues ani105 samostatných úloh.
- Zvolená coarse deduplikace dává **86 skupin podle dalšího kroku**, nikoli86 prokázaných atomických úloh. Primary kategorie jsou výlučné; další provider/runtime/PO limity se překrývají.
- **16/16 nynějších c9 zadání** je mapováno na16 těchto skupin,29 původních residual records a36 různých issue čísel. Dokončení těchto produktových kontrol zde nepředstírám.
- Existujících **58 records /715 coverage rows** ani575 leaves /19 roots /13 owner registries jsem nezměnil; hash původních canonical souborů zůstává shodný.

## Čísla a jejich jednotky

| Immediate next step | Coarse skupiny | Původní residual records |
|---|---:|---:|
| Implementovaný statický kontrakt k dočtení |22|37|
| Opravdu neprověřený statický inventory slice |3|3|
| Unavailable / unfinished approved provider |25|65|
| Budoucí psaná hranice / PO mapping |13|27|
| Již evidovaný finding / blocker (ne nová admission) |8|9|
| Pouze runtime verification |8|12|
| Normativní nejasnost |7|8|
| **Celkem** |**86**|**161**|

**25 coarse statických dalších kroků =16 současně přidělených +9 dosud nepřidělených.** Ostatních61 skupin není automaticky uzavíratelných dalším statickým průchodem. Některé mají i statický díl, ale immediate blocker je dodání provideru, PO/HITL, runtime oprávnění či známý finding. Tato klasifikace není execution aktivace.

Nepřidělených9: Core native read failure settlement; Core nesamplovaný generated-surface inventory; Portal cross-Attempt reserve convergence; Pricing independent bulk settlement; Privacy External Obligation history/linkage; Portal recovery settlement; Portal ambiguous email reissue; Party downstream type consumer inventory; Party unknown-source-context retention. Přesné nextsteps, origin pointers a limity jsou v `numeric-dashboard.json`.

100% používám **jen** pro svůj ohraničený record-origin/classification/link bookkeeping. Procento produktu nebo úplnosti povinných rule cuts nevypočítávám: atomic rules a překrývající se provider/runtime limity nemají doložený společný jmenovatel. C8 pěti exact slices ze110 je kategorie, nikoli podíl bezchybnosti produktu.

## Doložitelné zdroje a časová kvalifikace

- Primární inventář: [c8 final aftermap](../../continuation-8/coverage-residuals-after.json), `/finite_remaining_scope` (105) a `/package_residuals` (161). Každý origin je v [classified-residuals.json](classified-residuals.json), včetně `AM8-U01`…`AM8-U04`, `AP8-U-*`, `ACH-U*` a `CROSS8-*`, přesného původního obsahu a skutečných evidence IDs; nejde o klasifikaci podle názvu.
- [Scoped authority](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/README.md#L5-L25) odděluje context/ADR/issue/implementation. [ADR16](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/adr/0016-independently-deployable-microverticals.md#L38-L46) výslovně odděluje implemented seams od production acceptance. [Privacy context](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/contexts/privacy/CONTEXT.md#L1-L12) nepovyšuje cílovou sémantiku na dodané runtime providery. [ADR29](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/adr/0029-tax-launch-seller-regime-and-shipping-basis.md#L66-L81) ponechává legal/downstream hranice otevřené.
- [#893](https://github.com/TechsioCZ/ontos/issues/893) fresh body: explicitně **NOW pro route**; starý komentář s „while PARK“ není blanket current gate. [#1096](https://github.com/TechsioCZ/ontos/issues/1096) ponechává konkrétní wire mapping k HITL; [#1197](https://github.com/TechsioCZ/ontos/issues/1197) je cílová ICO discovery, ne hotová migrace. Raw bodies/comments i start/end comparison jsou v této evidence složce; source-records obsahuje retrieval a updated_at.
- [PR1211](https://github.com/TechsioCZ/ontos/pull/1211) je při mém fresh načtení již **merged2026-10-14T14:27:13Z**, draft=false, head`1e58692ffa3c818f01e60717f9ae16865db69589`. [PR1210](https://github.com/TechsioCZ/ontos/pull/1210) merged11:08:17Z, head`604dc9617d691a786edd53f90b82b3f9352d5fc3`. Starší residual věty pending/draft jsou zachovány jako historické; novější code se do70519 nepřimíchal. Všech5 fresh metadata a3 comment collections bylo při own end recheck obsahově stejné.
- `ONT-AUD-0054` je **již evidovaná normativní nejasnost**, ne potvrzený současný defect; po nezávislé numerické QA je primary **normative_ambiguity**. `0057`/`0058` již admission mají, proto jejich dřívější candidate-pending residuals nejsou nové findings. Známé0001/0020/0057 blocker masky neuzavírají neprokázanou Tier multi-line linkage.

## Nezávislá QA a omezení

[numeric-grouping-independent.json](numeric-grouping-independent.json) potvrdil161 indexů právě jednou,86 unikátních coarse skupin,161 origin matches a16 assignment mappings. Jeho0054 qualification byla zapracována. QA neprovádělo nezávislé nové produktové finding review.

Kandidáti: **0**. `whole_leaf_acceptance=false`, `runtime_acceptance=false`; finding-free balík není clean bill. Žádné opravy/API návrhy, installs/setup, DB/provider/live calls ani produktové testy. `constants_changed=[]`. Výstupy: [numeric-dashboard.json](../numeric-dashboard.json), [residual-triage9.json](../residual-triage9.json).
