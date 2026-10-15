# Nezávislé posouzení Privacy Subject identity

Auditovaný SHA: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Statická kontrola; žádné testy, DB, providery ani produktové změny.

## Verdikt

Kandidát `C8-CROSS-PARTY-SUBJECT` je podpořen **jen jako sémantický rozpor existujícího identity recordu**. Běžný owner může vytvořit Party typu ORGANIZATION. Privacy Create přijímá jeho opaque reference jako DATA_SUBJECT a nativní repository jej ukládá; governed registry Read vrací stejný tag. Není tvrzen únik dat, citlivý export, obejití Permission ani aktivace.

## Primární opora

- [#513](https://github.com/TechsioCZ/ontos/issues/513), pravidla1/5: Data Subject je člověk a Privacy Subject resolved Data Subject reference. Pravidlo6 dovoluje unresolved intake, nikoli jeho prezentování jako resolved subject. Vlastní fresh response: `issue-513-body.json`; časy/updated_at v JSON balíku.
- [Canonical context81–96](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/contexts/privacy/CONTEXT.md#L81-L96): natural person a explicit sufficiently resolved tagged subject.
- [Party nativní producer160–205](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/services/party-identity-persistence.service.ts#L160-L205): vlastní currentType z doloženého candidate a provenance. Ordinary Create předchází matching a subject-evidence gate; není to libovolný fake reference nebo mock.
- [Create Privacy Subject25–73](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/actions/create-privacy-subject.action.ts#L25-L73), [native insert1904–1939](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/persistence/privacy-operation-postgres-repository.ts#L1904-L1939), [protected read20–70](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/api/privacy-subjects.read.ts#L20-L70).
- [Record schema86–92](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/shared/domain/privacy-subject.ts#L86-L92) neobsahuje claim/intake/unresolved state; result se neposuzuje jako minimální request context.

## Adversarial kontroly a hranice

[PR863](https://github.com/TechsioCZ/ontos/pull/863) výslovně odkládá DSR verification/intake a další production dependencies. To brání tvrzení citlivého success, ale nemění natural-person význam DATA_SUBJECT. Default inactive, explicit authorization, trusted Tenant/LE, idempotency, RLS, result schema a skutečná transakční rollback cesta zůstávají platné. Same-Tenant ORGANIZATION s existujícím owner ref a validním UUID nevyvolává sám o sobě tyto chyby. SQL/audit/result failure by stále mohl rollbackovat; běh nebyl proveden.

UNRESOLVED je pouze sekundární uncertainty varianta. ORGANIZATION poskytuje rozhodující typový rozpor bez výběru budoucí assurance policy. ONT-AUD-0038 (Consent subject-scope binding) a ONT-AUD-0050 (Party Controller→LE cast) mají jiný kontrakt. ID nepřiděleno.

Celá leaf ani Privacy není akceptována. Artefakt: `../privacy-subject-identity-independent.json`; přesné řádky/citace: `code-evidence.json`.
