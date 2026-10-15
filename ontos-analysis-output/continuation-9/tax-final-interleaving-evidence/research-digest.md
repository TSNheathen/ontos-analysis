# TAX — final validation / commit interleaving (continuation 9)

Auditovaný kód: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Pouze statická analýza. **6 ohraničených řetězců, 5 native rulecuts, 0 nálezů**. Jeden early kandidát byl odmítnut po dohledání skutečného Core producer chain. Žádné whole-leaf ani runtime acceptance.

## Rozhodující native kontraevidence

TAX [live wiring](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/api/index.ts#L87-L131) poskytuje skutečný ModuleStateGateLive do makeActionRuntimeLive. Core [runtime L1821–1855](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L1821-L1855) volá `recheckWrite` **před owner handlerem**. Gate [L255–282](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/modules/module-state-gate.ts#L255-L282) bere `tenants` pro exact tenantId **FOR UPDATE**. Oba normální same-tenant TAX writes se proto serializují až do native commit/rollback.

Původní kandidát sledoval plain rule SELECT dvakrát → unconditional final insert proti rule-specific writer FOR UPDATE. Tato service-local mezera existuje, ale není dosažitelná normálním Core write producentem. Correction-first: final čeká a pak čte correction; final-first: correction handler vstoupí až po durable final. Přímý owner service nebo testovaný gate override není důkaz aktuální product race. Kandidát `TAX-FINAL-RULE-CORRECTION-INTERLEAVING` je **rejected**, žádné ID ani změna produktu.

## Ostatní přesné hranice

Fresh final zároveň drží vlastní [seller shared xact lock](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/services/order-tax-finalization.service.ts#L261-L289); [DECLARE](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/services/seller-vat-regime-declaration.service.ts#L499-L517) i skutečný [IMPORT](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/services/seller-vat-regime-declaration.service.ts#L589-L600) berou exclusive stejný scoped key. Samotná declaration revision podle [PO patch #930](https://github.com/TechsioCZ/ontos/issues/930#issuecomment-6112410173) není wrong-at-T důkaz.

[#930 F9/J](https://github.com/TechsioCZ/ontos/issues/930), [#942 F17–18](https://github.com/TechsioCZ/ontos/issues/942), [#944 F10](https://github.com/TechsioCZ/ontos/issues/944) a [#927 scoped D1 supersession](https://github.com/TechsioCZ/ontos/issues/927#issuecomment-6112408392) jsou zachovány. Není nutné rozhodnout sporný výklad poslední observation vs durable publication, protože normal correction interleaving je v současném native chain staticky vyloučeno. Žádný future požadavek ponechat globální lock se tím nestanoví.

Same-submission recovery zachová immutable původní final; [final read](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/services/order-tax-finalization.service.ts#L292-L367) připojí governing correction evidence, nikoli Order cancellation. Core resolveActionCommit používá původní invocation rowlock, není to Order-owned unknown commit/terminal predecessor closure. #331 je PARK; tento napsaný downstream handoff zůstává future_written_boundary, ne absence finding. Foreign source/T origin zůstává CALLER_SUPPLIED_UNVERIFIED.

## Zdroje a limity

Žádné testy, provisioning, DB, live provider ani product/GH mutations. Fresh own start/end decisive bodies/comments beze změny. PR1210 a PR1211 jsou nyní merged **po pinned SHA**; žádný jejich nový kód nebyl použit. Přesné quoted code/sha/lines, norm quotes, source snapshots/recheck a rejected-candidate rationale jsou v evidence JSON.

Artefakt: `../tax-final-interleaving.json`. `findings=[]`, `constants_changed=[]`. Finding-free package není clean bill pro TAX či Commerce.
