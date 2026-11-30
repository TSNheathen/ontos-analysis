# Streaming acceptance reconciliation — e204e62807a2485f962dc83b3a79d1ef7b24a288

Original GOLD #1443/#1434 says preserve exact original bytes. CORE_MEDIA.md:157 reports approval of verification while streaming. This is **REPORTED_APPROVED** session provenance, not a verified transcript; authority tracking is shared with D20-AUTH-F01, not a second issue.

`verifiedBody` (verified-read.ts:258–288) digests each chunk, ignores empty chunks as release triggers, holds the last nonempty chunk and releases it only after `verdictOf` (227–255): provider-declared framing complete, before/after identity stable, sealed size/hash equal. Earlier prefixes can leave before that verdict. `streamConfirmedBytes` converts later failure to `MediaDownloadAborted`; HTTP 200 headers alone do not establish a valid file.

Minimum acceptance wording: A successful **cleanly completed** GET returns exact sealed size/SHA256; a failed late verification cannot cleanly complete the body. The client must reject partial/aborted content. Do not claim zero bytes for late corruption, add mandatory whole-object buffering, or treat a GET digest as malware scan. Direct current CI-TEST-177/181 supports corruption/abort/recorder cases under MinIO; canonical #77 review and unmatched framing cases remain separate.
