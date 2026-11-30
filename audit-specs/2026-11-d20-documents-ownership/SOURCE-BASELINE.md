# Přípravný source baseline — 28. 11. 2026

> **NOVÝ PŘEDSTARTOVNÍ DODATEK (30. 11. 2026):** Přesný [source/authority delta](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PRE-RUN-DELTA-2026-11-30.md) je povinný preflight podklad. `cb5fb21f` je stále platný SHA pro níže zapsanou **historickou přípravu**, nikoli aktuální `ontos/main`; pozorovaný HEAD `e204e628` (63 commitů/157 souborů oproti baseline) se při skutečném P0 musí ověřit/připnout znovu. Nové účinné schválené D22 dodatky pro Ontos #1443 a #1446 z 29. 11. 2026 nebyly součástí níže uvedeného původního CI důkazu. Toto samo o sobě není důkaz produktové vady ani povolení nové downstream implementace.


Tento dokument popisuje přečtené zdroje při tvorbě zadání. Není finálním auditem ani closure rozhodnutím. Nebyly spuštěné nové produktové testy; existující CI artefakt byl přímo stažen, přečten a checksum ověřen. Budoucí D20-CTRL-01 musí vytvořit skutečný run freeze.

## Repozitáře

- SOURCE [ontos main cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc](https://github.com/TechsioCZ/ontos/commit/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc).
- WORKING base [ontos-analysis main 7e196636ae505c5f478ea6351344b2fa93cc920f](https://github.com/TechsioCZ/ontos-analysis/commit/7e196636ae505c5f478ea6351344b2fa93cc920f).
- Nová větev audit/2026-11-d20-documents-ownership. Produktové source paths nejsou kopie v analysis.

## Účinný D20 rámec

[#1428](https://github.com/TechsioCZ/ontos/issues/1428) + [GOLD komentář](https://github.com/TechsioCZ/ontos/issues/1428#issuecomment-7004681276), roadmap [#253](https://github.com/TechsioCZ/ontos/issues/253#issuecomment-5661414584), [ADR-0031](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/docs/adr/0031-core-media-launch-single-version-current.md) a [CORE_MEDIA.md](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/docs/architecture/CORE_MEDIA.md).

Core Media je Core-owned schopnost. Identita `{tenantId,moduleId:'core.media',resourceType:'core.media.asset',resourceId:mediaAssetId}`; jedna logická Current V1, revision=1; nové bytes nový asset. Media link není business assignment, permission ani druhý document store. Catalog vlastní purpose/order/setRevision/history, Core bytes/status/Current, Shell hosting/transport.

## Aktuální issue stav (pouze snapshot)

| Skupina | Issues | Stav |
|---|---|---|
| Root + parents | #1428, #1429, #1432, #1435, #1442, #1445 | open; specified + status:tracking |
| Aktivní leaves | #1430, #1433, #1434, #1436, #1443, #1446, #1447 | open; specified + status:now |
| Historie odmítnutého rozsahu | #1431, #1437, #1438, #1439, #1440, #1441, #1444 | closed/not_planned; neaktivovat |

Stará patička root body uvádí planning/not GOLD; nejde o aktuální závěr po GOLD komentáři a implementaci. Záznam této nekonzistence je SPEC_DRIFT kandidát, ne oprávnění měnit issue v tomto programu.

## Merge evidence

PR [#1544](https://github.com/TechsioCZ/ontos/pull/1544) až [#1552](https://github.com/TechsioCZ/ontos/pull/1552) jsou merged 22.–23. 11. 2026. Dokončovací [#1583](https://github.com/TechsioCZ/ontos/pull/1583) je merged 27. 11. 2026, SHA `666edb33f7e95e9393259154b2b9419476be85d3`. PR #1554/#1555 jsou closed, ale **merged=false**; samostatně nejsou důkazem dodání. Produktové assertions kontrolovat na konkrétním run SHA a proti aktuální autoritě.

## Převzatá přesná CI evidence

- [Run 46136470853](https://github.com/TechsioCZ/ontos/actions/runs/46136470853): exact source SHA cb5fb21fc6ad, celkově FAILURE.
- [Core Media job 140953540961](https://github.com/TechsioCZ/ontos/actions/runs/46136470853/job/140953540961): Owner Integration (2/10), SUCCESS; selhal jiný shard Owner Integration (8/10).
- [Artefakt 15260630260](https://github.com/TechsioCZ/ontos/actions/runs/46136470853/artifacts/15260630260): `core-media-evidence-1`, schema `ontos.core-media.ci-evidence/v1`, origin attempt 1, generatedAt 2026-11-28T10:55:52.447Z.
- ZIP SHA-256: `a01a9c2950a3c966b50da69cdb5bd452251aef02302765ed2725f2981860c5d7`; ověřeno proti GitHub digestu.
- **184 passed / 0 failed / 0 skipped / 13 souborů**, artifact status PASS. Kopie origin JSON je v `evidence/preparation/core-media-ci-cb5fb21.json`; metadata vedle ní zachovávají původ a omezení.
- Prostředí: PostgreSQL, SpiceDB, MinIO emulator; provider suites též R2 behavior mocks. Není to skutečný R2, Wasabi ani deployed Worker; seeded requester není plný login journey.

Skutečný compiled Catalog server chain pokrývá AVAILABLE/CURRENT_UNVERIFIED/ABSENT, reserve→ready, nový upload bez změny assignment a explicitní remove+assign se zachováním historie. Company selection, refused capability, provider outage a damaged object nejsou všechny prokázané skrz compiled Catalog server; Shell consumer stand-in/unit test má jinou evidence level. Celkový count není automatické splnění každé GOLD AC.

## Konkrétní kontroly pro feature tasks

| Pozorování z main | Význam pro zadání |
|---|---|
| Recorded decisions uvádí reserve→uploaded ID, client size/hash, byte edge a streaming verification jako přijaté | D20-CTRL ověří účinnou autoritu a reconciliuje starší GOLD; ne automaticky vracet implementaci. |
| Byte hop na uploaded row je bound reservation; fresh confirm permission přichází až po bytes | Přesně popsat accepted risk a jeho meze; běžnou access suite převzít z #34. |
| Download vypočítává digest za streamu a drží poslední chunk | Nepřislíbit nulový odtok chybných bytes; aborted/incomplete response není úspěšný verified download. |
| Current dělá stat+pin, HEAD pouze stat; bez pin může stejná délka zůstat AVAILABLE | Nezaměnit s plným SHA-256 readback; prověřit owner semantics a příslušný proof/gap. |
| conditional-create=unsupported dovoluje provider overwrite | Posoudit konkrétní deployment assumption a potvrzenou invariant; neměnit default ani provider bez rozhodnutí. |
| Catalog používá declaredCall + tři fáze, starý port byl odstraněn | Zdokumentovaná schválená odchylka #1443, přesný matching a setRevision fence. |
| Current allowlist obsahuje catalog | Žádná implicitní Content/Communications autorita ani cizí caller impersonation. |
| Integrity enrollment absent/ambiguous bezpečně přeruší download, ale nemusí uložit failed | Canonical #77/#95, konkrétní provozní prerequisite; ne vlastní Media identity store. |
| CORE_MEDIA Known gaps tvrdí adoption follow-up not filed, ale #1553 existuje | Přesný SPEC_DRIFT návrh a reuse existujícího issue. |

## Stávající downstream owners

- [Ontos #1553](https://github.com/TechsioCZ/ontos/issues/1553): capability release/adoption existujících tenantů. Žádný druhý rollout mechanismus ani implicitní grant.
- [Ontos #1456](https://github.com/TechsioCZ/ontos/issues/1456): Content reference/editorial použití a autorizovaná Content→Core cesta.
- [Ontos #1409](https://github.com/TechsioCZ/ontos/issues/1409): Communications business document resolution/disclosure. Produkční unavailableDocumentLinkOwnerLayer je fail-closed chybějící downstream kontrakt, nikoli absence Core storage.
- D25 [#1574](https://github.com/TechsioCZ/ontos/issues/1574)/[#1577](https://github.com/TechsioCZ/ontos/issues/1577) render/media; [#1572](https://github.com/TechsioCZ/ontos/issues/1572)/[#1576](https://github.com/TechsioCZ/ontos/issues/1576) lifecycle/cache. Attachment/private-no-store není hotový public image/CDN kontrakt.
- Privacy/retention/backup vlastní vlastní assessment. D20 audit nic automaticky nemaže, neaktivuje historical #1438–1441 a neslibuje produkční readiness.

Společný access/Current/disclosure audit patří analysis #34; integrity #77; graf/release #41/#42. Nový D20 řeší jejich přesné mapování do #1428 a unikátní delta, s kompatibilním receipt a bez duplicitní práce.
