# Metadata truth table — static observation, e204e62807a2485f962dc83b3a79d1ef7b24a288

Canonical field definitions: `identity-field-schema-map.json`. State provenance is owned once by `../D20-INGEST-01/ingest-provenance-state-map.json`. Read/HEAD/GET guarantees are consumed from `D20-CURRENT-01-T01`; that artifact was not yet published at this pass, so no independent read trace is claimed.

| Field | Source | Public meaning |
|---|---|---|
| exact four-field MediaAssetRef | trusted tenant + reserve invocation UUID; literals Core Media | reserved identity exists at uploaded, not usable success |
| originalFilename | optional caller provenance; DB NULL if omitted | optional key, never invented or renamed |
| displayFilename | required safe caller presentation name | independent rename changes only this field plus updatedAt |
| mimeType | nonblank caller recorded type | no sniff, malware-free or safe-render guarantee |
| ingestionSource | caller enum cross-checked with principal kind | provenance only, never a Permission |
| byteSize/contentSha256 | declared at reserve; replaced by actual verified read-back at ready | omitted before ready and after failed; contentVerified explicitly false |
| processingStatus | owner state | uploaded/scanning/ready/failed; scanning has no producer |
| sealedAt/storageObjectVersionRef | confirmation timestamp/optional provider pin | internal; pin is not revision; no re-pin flow asserted |
| provider/key/externalSourceRef/company/principal/timestamps | Core persistence | not metadata response fields |

`toMediaAssetMetadata` refuses inconsistent ready without seal/hash, and schema decodes published values. `contentVerified=true` means sealed ready identity, not a fresh byte read or permanent availability. A previously sealed asset later marked failed retains its sealed row facts but public size/hash are withheld. This correct behavior exposes a minor wording drift in public-contract.ts49–52, tracked D20-ID-01-F01.

Source: https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/media/public-contract.ts#L8-L112; https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/db/schema.ts#L1017-L1109. Runtime metadata/rename evidence is limited to exact CI assertions in `inherited-ci-assertions.json`; canonical #34 review is separate and pending. No local tests ran.
