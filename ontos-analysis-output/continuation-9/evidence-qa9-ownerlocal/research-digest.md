# QA9 — owner-local residualy

Pinned main `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Vše **ODVOZENO Z KÓDU**, žádný produktový test/provisioning/živá služba. QA nevytváří canonical ID a nedává celé leaf/runtime acceptance.

## Přesný rozsah
8 primary balíků; 42 jejich bounded coverage rows; 16 leaf assessments; 49 named residualů. Z nich20 static_checked,15 masked_provider_limit,7 future_written_boundary,4 unexamined_with_exact_nextstep,3 knownfinding. Tyto cuty se překrývají; není to procento produktu.

## Substantive primary kandidáti
- Party original-input retention: normal manual Add převádí kratší input1000004 na01000004 bez původní value v owner insert/history nebo Core audit. [#203 Implementation fix](https://github.com/TechsioCZ/ontos/issues/203) požaduje obě hodnoty; [#1197](https://github.com/TechsioCZ/ontos/issues/1197) supersedes pouze target owner, nikoli raw retention. [Normalizace L24–56](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/shared/domain/identifier-contracts.ts#L24-L56), [native Add L154–232](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/actions/add-party-official-identifier.action.ts#L154-L232). Podpořeno staticky, independent admission parent.
- CCC denial audit: [#300 Rule11](https://github.com/TechsioCZ/ontos/issues/300) požaduje every success/denial. [Grant L40–90](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/actions/grant-counterparty-commerce-access.action.ts#L40-L90) při schema-valid omitted reason selže před audit collector. [Core L2060–2073](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L2060-L2073) zvlášť persistuje jen permission denial.
- CCC remaining admin: [#2984–5](https://github.com/TechsioCZ/ontos/issues/298)/[#3019–10](https://github.com/TechsioCZ/ontos/issues/301) proti [latest native count L188–255](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/drizzle/20260921001000_access-routine-column-ambiguity/migration.sql#L188-L255). [Native Core nonhuman disable L313–354](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/auth/principal-management.ts#L313-L354) poskytuje skutečný producer disabled Principal se stále ACTIVE owner grantem. Default0009 a availability projekce jsou výslovné limity.

## Bez nového QA finding
- Anonymous expiry lexical resolver má jen unit-test source caller. Native subject/Consent nevolá tento helper; future boundary, ne injected mock vada. [helper L69–97](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/shared/domain/privacy-technology-consent.ts#L69-L97).
- Assort cross-seller a audit: management Currentness (ne pouze Evaluation) vrací UNAVAILABLE před handlerem. [owner Current L172–219](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/assortment/src/services/owner-authorization-current.ts#L172-L219). Native End/Create + audit jsou atomic; nelze tvrdit partial commit.
- Privacy old-version/multi-obligation/nonmaterial a Eligibility unresolved/reference/secondary-use zůstávají explicitní masked/future producer hranice. Local append/history, minimal persistence a CAS prověřeny, nikoli DSR/DELETE či pozitivní business authority.
- CCC named mutation7cutů prověřeno; zbytek all-owner matrix/history/UX je přesně otevřený, ne nový update API defect.

## Evidence QA
Final source citation gate:462quoted occurrences,1current EOF-overrun (`privacy-minimal-evidence`80–94 při EOF93). Předchozí Party a Assort endpoint chyby jsou historické/inflight a current primary je opravilo. Final1723reference occurrences,65invalid normative pointers pouze privacy-minimal; quotes v raw sources existují a map14unique keys je v `normative-pointer-corrections.json`. Primary/root musí upravit reference; QA primary soubory nepíše.

36vlastních fresh→end srovnání18issue bodies+comments nezměněno; záznamy mají přesné observed/retrieved times i updated_at. Nejde o tvrzení, že všechen GitHub zůstal stejný.

## Artefakty
`../evidence-qa9-ownerlocal.json`; vlastní `qa-code-evidence.json`, immutable `primary-snapshots/`, `citations-validation-final.json`, `primary-reference-validation-final.json`, `end-source-comparison.json`. Constants changed: none.

## Aktuální oprava evidence (15:40 UTC)
Privacy minimal primary později opravilo endpoint80–93 a named normative pointer artefakty. Aktuální package SHA256 `0a7fc1c490be87b58d9fcb8f7a4f8c6de6e7ae131574a8e58c39c25f36107bfd`:330reference occurrences,14normative source quote checks,38code citations PASS bez chyb. Předchozí462/65error gate je historický hash-qualified stav, nikoli aktuální blocker. Wholeleaf/runtime acceptance se nemění.
