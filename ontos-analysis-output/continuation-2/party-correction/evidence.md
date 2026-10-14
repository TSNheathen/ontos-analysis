# Party Correction — evidence at 70519ca01b2e725d796a784f6c18ddc1b93ea7ca

## Sources and authority
Current docs/README authority routes → OntOS context + Accepted ADR0015/0018 + app/docs/architecture/PARTY_REGISTRY.md. No product edits or tests.

## app/verticals/party-registry/src/services/party-correction.service.ts correctOfficialIdentifier
https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/services/party-correction.service.ts#L394-L509
```
394: const correctOfficialIdentifier = Effect.fn('PartyCorrectionService.correctOfficialIdentifier')(
395:   function* correctOfficialIdentifier(
396:     transaction: CorrectionTransaction,
397:     tenantId: string,
398:     command: IdentityCorrectionCommand,
399:     acceptance: {
400:       readonly actionInvocationId: string;
401:       readonly principalId: string;
402:     },
403:     now: Date,
404:   ) {
405:     let replacementOfficialIdentifierId: null | string = null;
406:     const correctedPartyId = command.partyId;
407:     yield* requireCanonicalCorrectionTarget(transaction, tenantId, command.partyId);
408:     const [targetRow] = yield* transaction
409:       .select()
410:       .from(partyOfficialIdentifiers)
411:       .where(
412:         and(
413:           eq(partyOfficialIdentifiers.tenantId, tenantId),
414:           eq(partyOfficialIdentifiers.officialIdentifierId, command.targetAssertionId),
415:           eq(partyOfficialIdentifiers.partyId, command.partyId),
416:         ),
417:       )
418:       .limit(1)
419:       .for('update')
420:       .pipe(Effect.mapError(unavailable));
421:     const target = yield* requireActiveCurrentAssertion(
422:       targetRow,
423:       'The target Official Identifier assertion is absent or not active',
424:     );
425:     const { officialIdentifierId } = target;
426:     // The shared tenant-qualified claim lock serializes releases against create/add/unarchive.
427:     // SAFETY: The persisted identifier columns are constrained to the closed identifier vocabulary.
428:     yield* lockAndResolveClaims(transaction, tenantId, [
429:       {
430:         identifierType: target.identifierTypeKey as NormalizedOfficialIdentifier['identifierType'],
431:         namespace: target.namespace as NormalizedOfficialIdentifier['namespace'],
432:         normalizedValue: target.normalizedValue,
433:         verification: target.verificationState as NormalizedOfficialIdentifier['verification'],
434:       },
435:     ]);
436:     const replacementIdentifier =
437:       command.replacementValue === undefined
438:         ? undefined
439:         : yield* Schema.decodeUnknownEffect(OfficialIdentifierInputSchema)({
440:             identifierType: target.identifierTypeKey,
441:             value: command.replacementValue,
442:             verification: 'UNVERIFIED',
443:           }).pipe(
444:             Effect.map(normalizeOfficialIdentifier),
445:             Effect.mapError((cause) =>
446:               attachCause(
447:                 new PartyCorrectionConflict({
448:                   code: 'party_correction_conflict',
449:                   reason: 'The replacement Official Identifier is not formally valid',
450:                 }),
451:                 cause,
452:               ),
453:             ),
454:           );
455:     yield* transaction
456:       .update(partyOfficialIdentifiers)
457:       .set({
458:         isCurrent: false,
459:         state: transitionedAssertionState(command.replacementValue),
460:         validTo: now,
461:       })
462:       .where(
463:         and(
464:           eq(partyOfficialIdentifiers.tenantId, tenantId),
465:           eq(partyOfficialIdentifiers.officialIdentifierId, target.officialIdentifierId),
466:         ),
467:       )
468:       .pipe(Effect.mapError(unavailable));
469:     yield* transaction
470:       .delete(partyIdentifierClaims)
471:       .where(
472:         and(
473:           eq(partyIdentifierClaims.tenantId, tenantId),
474:           eq(partyIdentifierClaims.officialIdentifierId, target.officialIdentifierId),
475:         ),
476:       )
477:       .pipe(Effect.mapError(unavailable));
478:     if (replacementIdentifier !== undefined) {
479:       const [replacement] = yield* transaction
480:         .insert(partyOfficialIdentifiers)
481:         .values({
482:           acceptedByActionInvocationId: acceptance.actionInvocationId,
483:           acceptedByPrincipalId: acceptance.principalId,
484:           identifierTypeKey: target.identifierTypeKey,
485:           namespace: replacementIdentifier.namespace,
486:           normalizedValue: replacementIdentifier.normalizedValue,
487:           partyId: command.partyId,
488:           policyVersion: command.policyVersion,
489:           provenanceMethod: command.provenance.method,
490:           provenanceSource: command.provenance.source,
491:           state: 'ACTIVE',
492:           supersedesOfficialIdentifierId: target.officialIdentifierId,
493:           tenantId,
494:           validFrom: now,
495:           verificationState: 'UNVERIFIED',
496:         })
497:         .returning()
498:         .pipe(Effect.mapError(unavailable));
499:       if (replacement === undefined) {
500:         return yield* unavailable();
501:       }
502:       replacementOfficialIdentifierId = replacement.officialIdentifierId;
503:     }
504: 
505:     return {
506:       correctedPartyId,
507:       officialIdentifierId,
508:       replacementOfficialIdentifierId,
509:       replacementAssertionId: replacementOfficialIdentifierId,
```

## app/verticals/party-registry/src/services/party-official-identifier-persistence.service.ts findCurrentMatchingIdentifier + addOfficialIdentifierRecord
https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/services/party-official-identifier-persistence.service.ts#L178-L217
```
178:   'PartyOfficialIdentifierPersistenceService.findCurrentMatchingIdentifier',
179: )(function* findCurrentIdentifier(
180:   transaction: Pick<PartyTransaction, 'select'>,
181:   tenantId: string,
182:   partyId: string,
183:   identifier: NormalizedOfficialIdentifier,
184:   lockForUpdate: boolean,
185: ) {
186:   const query = transaction
187:     .select()
188:     .from(partyOfficialIdentifiers)
189:     .where(
190:       and(
191:         eq(partyOfficialIdentifiers.tenantId, tenantId),
192:         eq(partyOfficialIdentifiers.partyId, partyId),
193:         eq(partyOfficialIdentifiers.identifierTypeKey, identifier.identifierType),
194:         eq(partyOfficialIdentifiers.namespace, identifier.namespace),
195:         eq(partyOfficialIdentifiers.normalizedValue, identifier.normalizedValue),
196:         eq(partyOfficialIdentifiers.state, 'ACTIVE'),
197:         eq(partyOfficialIdentifiers.isCurrent, true),
198:       ),
199:     )
200:     .limit(1);
201:   const [existing] = yield* (lockForUpdate ? query.for('update') : query).pipe(Effect.mapError(unavailable));
202:   return existing;
203: });
204: 
205: export const addOfficialIdentifierRecord = Effect.fn(
206:   'PartyOfficialIdentifierPersistenceService.addOfficialIdentifierRecord',
207: )(function* addIdentifier(
208:   transaction: Pick<PartyTransaction, 'insert' | 'select'>,
209:   tenantId: string,
210:   partyId: string,
211:   identifier: NormalizedOfficialIdentifier,
212:   input: MatchingIdentifierAcceptanceInput,
213: ) {
214:   const existing = yield* findCurrentMatchingIdentifier(transaction, tenantId, partyId, identifier, false);
215:   if (existing !== undefined) {
216:     return existing;
217:   }
```

## app/verticals/party-registry/src/db/schema.ts partyOfficialIdentifiers + activePeriodColumns
https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/db/schema.ts#L72-L80
```
72:   policyVersion: text('policy_version').notNull(),
73: });
74: 
75: const activePeriodColumns = () => ({
76:   validFrom: validFrom(),
77:   validTo: validTo(),
78:   recordedAt: recordedAt(),
79:   state: text('state').default('ACTIVE').notNull(),
80:   isCurrent: boolean('is_current').default(true).notNull(),
```

## app/verticals/party-registry/src/db/schema.ts partyOfficialIdentifiers constraints
https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/db/schema.ts#L270-L326
```
270: export const partyOfficialIdentifiers = enableGovernedRls(
271:   partySchema.table(
272:     'party_official_identifiers',
273:     {
274:       officialIdentifierId: uuid('official_identifier_id').defaultRandom().primaryKey(),
275:       tenantId: uuid('tenant_id').notNull(),
276:       partyId: uuid('party_id').notNull(),
277:       identifierTypeKey: text('identifier_type_key').notNull(),
278:       namespace: text('namespace').notNull(),
279:       jurisdiction: text('jurisdiction').default('CZ').notNull(),
280:       normalizedValue: text('normalized_value').notNull(),
281:       ...activePeriodColumns(),
282:       provenanceSource: text('provenance_source').notNull(),
283:       provenanceMethod: text('provenance_method').notNull(),
284:       externalEvidence: jsonb('external_evidence').$type<EncodedAresAppliedEvidence>(),
285:       verificationState: text('verification_state').default('UNVERIFIED').notNull(),
286:       verifiedByPrincipalId: uuid('verified_by_principal_id'),
287:       verifiedAt: timestamp('verified_at', { withTimezone: true }),
288:       acceptedByActionInvocationId: uuid('accepted_by_action_invocation_id').notNull(),
289:       acceptedByPrincipalId: uuid('accepted_by_principal_id').notNull(),
290:       policyVersion: text('policy_version').notNull(),
291:       supersedesOfficialIdentifierId: uuid('supersedes_official_identifier_id'),
292:       retractsOfficialIdentifierId: uuid('retracts_official_identifier_id'),
293:     },
294:     (table) => [
295:       unique('party_official_identifiers_tenant_id_uk').on(table.tenantId, table.officialIdentifierId),
296:       foreignKey({
297:         columns: [table.tenantId, table.partyId],
298:         foreignColumns: [parties.tenantId, parties.partyId],
299:         name: 'party_official_identifiers_tenant_party_fk',
300:       }).onDelete('restrict'),
301:       foreignKey({
302:         columns: [table.tenantId, table.supersedesOfficialIdentifierId],
303:         foreignColumns: [table.tenantId, table.officialIdentifierId],
304:         name: 'party_official_identifiers_tenant_supersedes_fk',
305:       }).onDelete('restrict'),
306:       foreignKey({
307:         columns: [table.tenantId, table.retractsOfficialIdentifierId],
308:         foreignColumns: [table.tenantId, table.officialIdentifierId],
309:         name: 'party_official_identifiers_tenant_retracts_fk',
310:       }).onDelete('restrict'),
311:       index('party_official_identifiers_party_idx').on(table.tenantId, table.partyId, table.identifierTypeKey),
312:       check('party_official_identifiers_type_ck', sql`${table.identifierTypeKey} in ('ICO', 'CZ_DIC')`),
313:       check(
314:         'party_official_identifiers_normalized_value_ck',
315:         sql`(${table.identifierTypeKey} = 'ICO' and ${table.normalizedValue} ~ '^[0-9]{8}$') or (${table.identifierTypeKey} = 'CZ_DIC' and ${table.normalizedValue} ~ '^CZ[0-9]{8,10}$')`,
316:       ),
317:       ...activePeriodConstraints('party_official_identifiers', table),
318:       check(
319:         'party_official_identifiers_verification_ck',
320:         sql`${table.verificationState} in ('UNVERIFIED', 'VERIFIED', 'REJECTED') and (${table.verificationState} <> 'VERIFIED' or ${table.verifiedAt} is not null)`,
321:       ),
322:       externalEvidenceConstraint('party_official_identifiers_external_evidence_ck', table.externalEvidence),
323:       ...tenantRlsPolicies('party_official_identifiers_tenant', table.tenantId),
324:     ],
325:   ),
326: );
```

## app/verticals/party-registry/src/services/party-official-identifier-persistence.service.ts listOfficialIdentifierHistory
https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/services/party-official-identifier-persistence.service.ts#L545-L594
```
545: const identifierDto = (row: typeof partyOfficialIdentifiers.$inferSelect): OfficialIdentifierAssertion => ({
546:   externalEvidence: row.externalEvidence,
547:   // SAFETY: the database CHECK permits only supported identifier types.
548:   identifierType: row.identifierTypeKey as 'ICO' | 'CZ_DIC',
549:   namespace: row.namespace,
550:   normalizedValue: row.normalizedValue,
551:   officialIdentifierRef: makePartyOfficialIdentifierRef(row.tenantId, row.officialIdentifierId),
552:   partyRef: makePartyRef(row.tenantId, row.partyId),
553:   recordedAt: row.recordedAt.toISOString(),
554:   // SAFETY: the database CHECK constrains assertion state to this contract.
555:   state: row.state as OfficialIdentifierAssertion['state'],
556:   validFrom: row.validFrom.toISOString(),
557:   validTo: row.validTo?.toISOString() ?? null,
558:   // SAFETY: the database CHECK constrains verification to this contract.
559:   verification: row.verificationState as OfficialIdentifierAssertion['verification'],
560: });
561: export const findOfficialIdentifierRecord = (
562:   transaction: Pick<PartyTransaction, 'select'>,
563:   tenantId: string,
564:   identifierId: string,
565: ) =>
566:   transaction
567:     .select()
568:     .from(partyOfficialIdentifiers)
569:     .where(
570:       and(
571:         eq(partyOfficialIdentifiers.tenantId, tenantId),
572:         eq(partyOfficialIdentifiers.officialIdentifierId, identifierId),
573:       ),
574:     )
575:     .limit(1)
576:     .pipe(
577:       Effect.mapError(unavailable),
578:       Effect.map(([row]) =>
579:         row === undefined ? ({ _tag: 'not_found' } as const) : ({ _tag: 'found', value: identifierDto(row) } as const),
580:       ),
581:     );
582: export const listOfficialIdentifierHistory = (
583:   transaction: Pick<PartyTransaction, 'select'>,
584:   tenantId: string,
585:   partyId: string,
586: ) =>
587:   transaction
588:     .select()
589:     .from(partyOfficialIdentifiers)
590:     .where(and(eq(partyOfficialIdentifiers.tenantId, tenantId), eq(partyOfficialIdentifiers.partyId, partyId)))
591:     .pipe(
592:       Effect.mapError(unavailable),
593:       Effect.map((rows) => rows.map(identifierDto)),
594:     );
```

## app/verticals/party-registry/api/party-command-registrations.ts partyCommandRegistrations.correctPartyFact
https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/api/party-command-registrations.ts#L29-L35
```
29: export const partyCommandRegistrations = {
30:   addContactPoint: addContactPointAction,
31:   addPartyOfficialIdentifier: addPartyOfficialIdentifierAction,
32:   archiveParty: archivePartyAction,
33:   confirmDuplicateParties: confirmDuplicatePartiesAction,
34:   correctPartyFact: correctPartyFactAction,
35:   counterpartyCustomerOnboard: counterpartyCustomerOnboardAction,
```

## app/verticals/party-registry/src/actions/correct-party-fact.action.ts correctPartyFactAction factory
https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/actions/correct-party-fact.action.ts#L96-L105
```
96:   handle,
97:   (transaction, scope) =>
98:     Effect.succeed({
99:       correct: (payload: PartyCorrectionCommand, actionInvocationId: string) =>
100:         correctPartyFactRecord(transaction, scope.tenantId, payload, {
101:           actionInvocationId,
102:           principalId: scope.principalId,
103:         }),
104:     }),
105: );
```

## app/verticals/party-registry/src/actions/add-party-official-identifier.action.ts addPartyOfficialIdentifierAction.add (reachable X+Y acceptance)
https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/actions/add-party-official-identifier.action.ts#L150-L215
```
150:       add: Effect.fn('addPartyOfficialIdentifierAction.add')(function* add(
151:         payload: AddPartyOfficialIdentifierPayload,
152:         actionInvocationId: string,
153:       ) {
154:         const now = yield* DateTime.nowAsDate;
155:         if (DateTime.toDateUtc(DateTime.makeUnsafe(payload.validFrom)) > now) {
156:           return yield* new OfficialIdentifierInvalid({
157:             code: 'party_official_identifier_invalid',
158:             reason: 'Future identifier acceptance requires a scheduled lifecycle operation',
159:           });
160:         }
161:         const partyResult = yield* lockOfficialIdentifierPartyRecord(
162:           transaction,
163:           scope.tenantId,
164:           payload.partyRef.resourceId,
165:         );
166:         const party = yield* Match.value(partyResult).pipe(
167:           Match.tag('not_found', () =>
168:             Effect.fail(
169:               new PartyNotFound({
170:                 code: 'party_not_found',
171:                 partyId: partyIdFromString(payload.partyRef.resourceId),
172:                 reason: 'The Party does not exist',
173:               }),
174:             ),
175:           ),
176:           Match.tag('conflict', () =>
177:             Effect.fail(
178:               new OfficialIdentifierClaimConflict({
179:                 code: 'party_identifier_claim_conflict',
180:                 reason: 'Official Identifiers cannot be added to an archived Party',
181:               }),
182:             ),
183:           ),
184:           Match.tag('found', ({ value }) => Effect.succeed(value)),
185:           Match.exhaustive,
186:         );
187:         const identifier = normalizeOfficialIdentifier(payload.identifier);
188:         const partyType = yield* Schema.decodeUnknownEffect(PartyTypeSchema)(party.currentType).pipe(
189:           Effect.mapError(persistenceUnavailable),
190:         );
191:         if (qualifiesForExclusiveClaim(identifier, partyType, PARTY_EXACT_CLAIM_RULE_VERSION)) {
192:           const [claim] = yield* lockAndResolveClaims(transaction, scope.tenantId, [identifier]);
193:           if (claim?.partyId !== undefined && claim.partyId !== payload.partyRef.resourceId) {
194:             return yield* new OfficialIdentifierClaimConflict({
195:               code: 'party_identifier_claim_conflict',
196:               reason: 'This strong identifier is already claimed by a Party',
197:             });
198:           }
199:         }
200:         const record = yield* addOfficialIdentifierRecord(
201:           transaction,
202:           scope.tenantId,
203:           payload.partyRef.resourceId,
204:           identifier,
205:           {
206:             actionInvocationId,
207:             externalEvidence: payload.externalEvidence,
208:             matchRuleVersion: PARTY_EXACT_CLAIM_RULE_VERSION,
209:             partyType,
210:             principalId: scope.principalId,
211:             provenanceMethod: payload.provenanceMethod,
212:             provenanceSource: payload.provenanceSource,
213:             validFrom: DateTime.formatIso(DateTime.makeUnsafe(payload.validFrom)),
214:           },
215:         );
```

## app/verticals/party-registry/drizzle/20260903174425_yummy_glorian/migration.sql Official Identifier runtime DDL uniqueness
https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/drizzle/20260903174425_yummy_glorian/migration.sql#L415-L444
```
415: CREATE TABLE "party"."party_official_identifiers" (
416: 	"official_identifier_id" uuid PRIMARY KEY DEFAULT gen_random_uuid() NOT NULL,
417: 	"tenant_id" uuid NOT NULL,
418: 	"party_id" uuid NOT NULL,
419: 	"identifier_type_key" text NOT NULL,
420: 	"namespace" text NOT NULL,
421: 	"jurisdiction" text DEFAULT 'CZ' NOT NULL,
422: 	"normalized_value" text NOT NULL,
423: 	"valid_from" timestamp with time zone NOT NULL,
424: 	"valid_to" timestamp with time zone,
425: 	"recorded_at" timestamp with time zone DEFAULT now() NOT NULL,
426: 	"state" text DEFAULT 'ACTIVE' NOT NULL,
427: 	"is_current" boolean DEFAULT true NOT NULL,
428: 	"provenance_source" text NOT NULL,
429: 	"provenance_method" text NOT NULL,
430: 	"external_evidence" jsonb,
431: 	"verification_state" text DEFAULT 'UNVERIFIED' NOT NULL,
432: 	"verified_by_principal_id" uuid,
433: 	"verified_at" timestamp with time zone,
434: 	"accepted_by_action_invocation_id" uuid NOT NULL,
435: 	"accepted_by_principal_id" uuid NOT NULL,
436: 	"policy_version" text NOT NULL,
437: 	"supersedes_official_identifier_id" uuid,
438: 	"retracts_official_identifier_id" uuid,
439: 	CONSTRAINT "party_official_identifiers_tenant_id_uk" UNIQUE("tenant_id","official_identifier_id"),
440: 	CONSTRAINT "party_official_identifiers_type_ck" CHECK ("party"."party_official_identifiers"."identifier_type_key" in ('ICO', 'CZ_DIC')),
441: 	CONSTRAINT "party_official_identifiers_normalized_value_ck" CHECK (("party"."party_official_identifiers"."identifier_type_key" = 'ICO' and "party"."party_official_identifiers"."normalized_value" ~ '^[0-9]{8}$') or ("party"."party_official_identifiers"."identifier_type_key" = 'CZ_DIC' and "party"."party_official_identifiers"."normalized_value" ~ '^CZ[0-9]{8,10}$')),
442: 	CONSTRAINT "party_official_identifiers_interval_ck" CHECK ("party"."party_official_identifiers"."valid_to" is null or "party"."party_official_identifiers"."valid_to" >= "party"."party_official_identifiers"."valid_from"),
443: 	CONSTRAINT "party_official_identifiers_state_ck" CHECK ("party"."party_official_identifiers"."state" in ('ACTIVE', 'ENDED', 'SUPERSEDED', 'RETRACTED', 'DISPUTED') and (("party"."party_official_identifiers"."state" = 'ACTIVE' and "party"."party_official_identifiers"."is_current") or ("party"."party_official_identifiers"."state" <> 'ACTIVE' and not "party"."party_official_identifiers"."is_current"))),
444: 	CONSTRAINT "party_official_identifiers_verification_ck" CHECK ("party"."party_official_identifiers"."verification_state" in ('UNVERIFIED', 'VERIFIED', 'REJECTED') and ("party"."party_official_identifiers"."verification_state" <> 'VERIFIED' or "party"."party_official_identifiers"."verified_at" is not null)),
```

## Independent check
Parent independently confirmed no current-value uniqueness and replacement direct insert; standard Add reuses existing assertion. PR865 does not address replacement duplicate.