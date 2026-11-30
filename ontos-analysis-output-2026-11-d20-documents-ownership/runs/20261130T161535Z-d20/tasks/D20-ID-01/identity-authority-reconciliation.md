# Identity authority reconciliation — e204e62807a2485f962dc83b3a79d1ef7b24a288

- Ontos #1430 GOLD BR-01–13 defines exact identity, truthful metadata, rename-only presentation and owner assignments. Code uses core.media / core.media.asset / UUID IDs, and public provider metadata is omitted.
- ADR-0031 accepted Launch decision permits one derived Current revision=1, rejects second DocumentVersion/current pointer/V2. Closed not_planned #1431/#1444 remain historical, not denominator obligations.
- Reservation returns an uploaded MediaAssetRef; success remains only ready. Client size/hash declarations are withheld until confirmed. CORE_MEDIA.md161 reports approval26Nov: REPORTED_APPROVED, not independently verified session approval. Shared provenance gap is D20-INGEST-01-F02, not an implementation defect or automatic revert.
- #1443 amendment https://github.com/TechsioCZ/ontos/issues/1443#issuecomment-7253941361 permits only authentic document-owner workload under approved type/form. It changes no identity/upload/Current/Catalog obligation; no #1668 activation or impersonation.
- One source comment incorrectly describes all failed-row metadata as only declaration; D20-ID-01-F01 is non-blocking documentation drift, not a broken metadata projection.

Evidence: https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/docs/adr/0031-core-media-launch-single-version-current.md#L25-L64; https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/docs/architecture/CORE_MEDIA.md#L155-L166; https://github.com/TechsioCZ/ontos/issues/1430#issuecomment-6795308378. No local test executed. Exact current CI inherited per assertion, never old cb5fb21 count as equivalent proof.
